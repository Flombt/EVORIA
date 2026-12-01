// Optional Windows laboratory adapter. The shipped waterfall has no native dependency.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <d3d12.h>
#include <dxgi.h>
#include <wrl/client.h>
#include <array>
#include <atomic>
#include <cstdint>
#include "IUnityGraphics.h"
#include "IUnityGraphicsD3D12.h"

using Microsoft::WRL::ComPtr;

namespace {
constexpr int kBegin = 5701;
constexpr int kEnd = 5702;
constexpr unsigned kFrames = 16384;
constexpr unsigned kInFlight = 32;

struct Slot {
    ComPtr<ID3D12CommandAllocator> allocators[2];
    ComPtr<ID3D12GraphicsCommandList> lists[2];
    UINT64 previous = 0;
    int current = -1;
};

IUnityGraphics* graphics = nullptr;
IUnityInterfaces* interfaces = nullptr;
IUnityGraphicsD3D12v7* d3d = nullptr;
ID3D12CommandQueue* queue = nullptr;
ComPtr<ID3D12Fence> fence;
ComPtr<ID3D12QueryHeap> queries;
ComPtr<ID3D12Resource> readback;
std::array<Slot, kInFlight> slots;
std::array<std::atomic_bool, kFrames> submitted{};
std::atomic_bool ready{false};
const UINT64* timestamps = nullptr;
UINT64 frequency = 0;
UINT64 lastSubmitted = 0;
HANDLE onComplete = nullptr;

bool initialize()
{
    auto* device = d3d->GetDevice();
    queue = d3d->GetCommandQueue();
    if (!device || !queue || FAILED(queue->GetTimestampFrequency(&frequency)) || !frequency)
        return false;
    D3D12_QUERY_HEAP_DESC queryDesc{D3D12_QUERY_HEAP_TYPE_TIMESTAMP, 2 * kFrames, 0};
    if (FAILED(device->CreateQueryHeap(&queryDesc,IID_PPV_ARGS(&queries))) ||
        FAILED(device->CreateFence(0,D3D12_FENCE_FLAG_NONE,IID_PPV_ARGS(&fence))))
        return false;
    D3D12_HEAP_PROPERTIES heap{};
    heap.Type = D3D12_HEAP_TYPE_READBACK;
    heap.CreationNodeMask = heap.VisibleNodeMask = 1;
    D3D12_RESOURCE_DESC desc{};
    desc.Dimension = D3D12_RESOURCE_DIMENSION_BUFFER;
    desc.Width = 2 * kFrames * sizeof(UINT64);
    desc.Height = desc.DepthOrArraySize = desc.MipLevels = 1;
    desc.SampleDesc.Count = 1;
    desc.Layout = D3D12_TEXTURE_LAYOUT_ROW_MAJOR;
    if (FAILED(device->CreateCommittedResource(&heap,D3D12_HEAP_FLAG_NONE,&desc,
              D3D12_RESOURCE_STATE_COPY_DEST,nullptr,IID_PPV_ARGS(&readback))))
        return false;
    void* memory = nullptr;
    if (FAILED(readback->Map(0,nullptr,&memory)))
        return false;
    timestamps = static_cast<const UINT64*>(memory);
    onComplete = CreateEventW(nullptr,false,false,nullptr);
    return onComplete != nullptr;
}

bool waitFor(UINT64 value)
{
    return fence->GetCompletedValue() >= value ||
           (SUCCEEDED(fence->SetEventOnCompletion(value,onComplete)) &&
            WaitForSingleObject(onComplete,2000) == WAIT_OBJECT_0);
}

bool open(Slot& slot, int phase)
{
    auto& allocator = slot.allocators[phase];
    auto& list = slot.lists[phase];
    if (list)
        return SUCCEEDED(allocator->Reset()) && SUCCEEDED(list->Reset(allocator.Get(),nullptr));
    auto* device = d3d->GetDevice();
    return SUCCEEDED(device->CreateCommandAllocator(D3D12_COMMAND_LIST_TYPE_DIRECT,IID_PPV_ARGS(&allocator))) &&
           SUCCEEDED(device->CreateCommandList(0,D3D12_COMMAND_LIST_TYPE_DIRECT,
                                               allocator.Get(),nullptr,IID_PPV_ARGS(&list)));
}

void UNITY_INTERFACE_API sample(int event, void* context)
{
    const auto index = static_cast<unsigned>(reinterpret_cast<uintptr_t>(context));
    if (!d3d || index >= kFrames) return;
    if (!ready.load(std::memory_order_acquire)) {
        static bool attempted = false;
        if (attempted) return;
        attempted = true;
        if (!initialize()) return;
        ready.store(true,std::memory_order_release);
    }

    Slot& slot = slots[index % kInFlight];
    const int phase = event == kBegin ? 0 : 1;
    if (phase == 0) {
        if (!waitFor(slot.previous)) return;
        slot.current = -1;
    } else if (slot.current != static_cast<int>(index)) {
        return;
    }
    if (!open(slot,phase)) return;
    auto* command = slot.lists[phase].Get();
    const UINT query = index * 2;
    command->EndQuery(queries.Get(),D3D12_QUERY_TYPE_TIMESTAMP,query + phase);
    if (phase == 1)
        command->ResolveQueryData(queries.Get(),D3D12_QUERY_TYPE_TIMESTAMP,query,2,
                                  readback.Get(),query * sizeof(UINT64));
    if (FAILED(command->Close())) return;
    ID3D12CommandList* commands[] = {command};
    queue->ExecuteCommandLists(1,commands);
    slot.current = static_cast<int>(index);
    if (phase == 1 && SUCCEEDED(queue->Signal(fence.Get(),index + 1))) {
        slot.previous = lastSubmitted = index + 1;
        submitted[index].store(true,std::memory_order_release);
    }
}

void release()
{
    const bool wasReady = ready.exchange(false,std::memory_order_acq_rel);
    if (wasReady && fence)
        waitFor(lastSubmitted);
    for (auto& slot : slots) slot = Slot{};
    if (readback && timestamps) {
        const D3D12_RANGE noWrites{0,0};
        readback->Unmap(0,&noWrites);
    }
    timestamps = nullptr;
    readback.Reset();
    fence.Reset();
    queries.Reset();
    if (onComplete) CloseHandle(onComplete);
    onComplete = nullptr;
    d3d = nullptr;
}

void UNITY_INTERFACE_API onDevice(UnityGfxDeviceEventType event)
{
    if (event == kUnityGfxDeviceEventInitialize && graphics->GetRenderer() == kUnityGfxRendererD3D12) {
        d3d = interfaces->Get<IUnityGraphicsD3D12v7>();
        if (d3d) {
            UnityD3D12PluginEventConfig config{
                kUnityD3D12GraphicsQueueAccess_Allow,
                kUnityD3D12EventConfigFlag_FlushCommandBuffers | kUnityD3D12EventConfigFlag_SyncWorkerThreads,
                false
            };
            d3d->ConfigureEvent(kBegin,&config);
            d3d->ConfigureEvent(kEnd,&config);
        }
    } else if (event == kUnityGfxDeviceEventShutdown) {
        release();
    }
}
}

extern "C" void UNITY_INTERFACE_EXPORT UNITY_INTERFACE_API UnityPluginLoad(IUnityInterfaces* api)
{
    interfaces = api;
    graphics = api->Get<IUnityGraphics>();
    graphics->RegisterDeviceEventCallback(onDevice);
    onDevice(kUnityGfxDeviceEventInitialize);
}

extern "C" void UNITY_INTERFACE_EXPORT UNITY_INTERFACE_API UnityPluginUnload()
{
    graphics->UnregisterDeviceEventCallback(onDevice);
    release();
}

extern "C" UnityRenderingEventAndData UNITY_INTERFACE_EXPORT UNITY_INTERFACE_API Wat057GetEvent()
{
    return d3d ? sample : nullptr;
}

extern "C" double UNITY_INTERFACE_EXPORT UNITY_INTERFACE_API Wat057ReadMs(int index)
{
    if (index < 0 || index >= kFrames || !ready.load(std::memory_order_acquire) ||
        !submitted[index].load(std::memory_order_acquire) ||
        fence->GetCompletedValue() < static_cast<UINT64>(index) + 1)
        return -1;
    const auto from = timestamps[index * 2];
    const auto to = timestamps[index * 2 + 1];
    return to > from && from > 0 ? 1000. * (to - from) / frequency : -1;
}
