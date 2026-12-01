using UnityEngine;

/// <summary>
/// IA autonome legere de deplacement en foret pour les 17 animaux LOD0 d'EVORIA.
/// Attachez ce composant sur n'importe quel Prefab animal (ex: ours_brun_lod0, cerf_elaphe_lod0).
/// S'adapte automatiquement a la hauteur du Terrain Unity sans necessiter de NavMesh complexe.
/// </summary>
public class EVORIA_AnimalWanderAI : MonoBehaviour
{
    [Header("Parametres de deplacement")]
    public float walkSpeed = 1.6f;
    public float turnSpeed = 3.5f;
    public float wanderRadius = 18.0f;
    public Vector2 idleDurationRange = new Vector2(2.5f, 6.0f);
    public LayerMask groundMask = ~0;

    private Vector3 _homePos;
    private Vector3 _targetPos;
    private float _idleTimer;
    private bool _isWaiting;

    private void Start()
    {
        _homePos = transform.position;
        PickNextDestination();
    }

    private void Update()
    {
        if (_isWaiting)
        {
            _idleTimer -= Time.deltaTime;
            if (_idleTimer <= 0f)
            {
                _isWaiting = false;
                PickNextDestination();
            }
            return;
        }

        Vector3 flatDelta = _targetPos - transform.position;
        flatDelta.y = 0f;
        if (flatDelta.sqrMagnitude < 0.35f)
        {
            _isWaiting = true;
            _idleTimer = Random.Range(idleDurationRange.x, idleDurationRange.y);
            return;
        }

        Quaternion targetRot = Quaternion.LookRotation(flatDelta.normalized, Vector3.up);
        transform.rotation = Quaternion.Slerp(transform.rotation, targetRot, turnSpeed * Time.deltaTime);
        transform.position += transform.forward * (walkSpeed * Time.deltaTime);
        SnapToGround();
    }

    private void PickNextDestination()
    {
        Vector2 rnd = Random.insideUnitCircle * wanderRadius;
        _targetPos = _homePos + new Vector3(rnd.x, 0f, rnd.y);
    }

    private void SnapToGround()
    {
        Vector3 rayOrigin = transform.position + Vector3.up * 5.0f;
        if (Physics.Raycast(rayOrigin, Vector3.down, out RaycastHit hit, 20.0f, groundMask))
        {
            Vector3 p = transform.position;
            p.y = hit.point.y;
            transform.position = p;
        }
    }
}
