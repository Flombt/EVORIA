(function () {
  "use strict";
  const pages = Object.fromEntries([...document.querySelectorAll("nav a")].map(a => [a.dataset.page, a.textContent]));
  const view = document.querySelector("#view");
  const notice = document.querySelector("#notice");
  const modal = document.querySelector("#preview");
  const state = {page: "", campaign: "night", queueOffset: 0, galleryOffset: 0, filters: {}, serial: 0};
  const states = {Pending: "En attente", Running: "En cours", Completed: "Générée", Failed: "Échec",
    Paused: "En pause", Rejected: "Rejetée", Selected: "Sélectionnée", Pausing: "Pause demandée",
    Stopped: "Arrêtée", Stopping: "Arrêt demandé", Complete: "Terminée", Interrupted: "Interrompue"};
  const kindLabels = {ai_generated: "Générée par IA", ai_edited: "Retouchée", photo: "Photographie", blender: "Rendu Blender"};
  const num = (value, digits = 0) => value === null || value === undefined ? "—" : Number(value).toLocaleString("fr-FR", {maximumFractionDigits: digits});
  const when = value => value ? new Date(value).toLocaleString("fr-FR", {dateStyle: "short", timeStyle: "short"}) : "—";
  const dims = row => `${row.actual_width} × ${row.actual_height}`;
  const cat = code => state.catalog.categories[code]?.label ?? code;
  const taxon = code => state.species[code]?.common ?? code;
  const label = code => states[code] ?? code ?? "Prête";
  const delta = seconds => {
    if (seconds == null) return "—";
    const m = Math.ceil(seconds / 60);
    return m < 60 ? `${m} min` : `${Math.floor(m / 60)} h ${String(m % 60).padStart(2, "0")}`;
  };

  function h(tag, attrs = {}, ...children) {
    const node = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (v === null || v === false || v === undefined) continue;
      if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
      else node.setAttribute(k, v === true ? "" : v);
    }
    node.append(...children.flat(Infinity).filter(v => v !== null && v !== undefined && v !== false));
    return node;
  }

  function msg(text, isError = false) {
    notice.textContent = text;
    notice.hidden = !text;
    notice.classList.toggle("error", isError);
  }

  async function api(path, body) {
    const response = await fetch("/api" + path, body === undefined ? {} : {
      method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)
    });
    if (!response.ok) {
      const problem = await response.json().catch(() => ({}));
      const detail = typeof problem.detail === "string" ? problem.detail : `Erreur locale (${response.status})`;
      throw new Error(detail);
    }
    return response.json();
  }

  function act(fn, css = "", text, attrs = {}) {
    return h("button", {...attrs, type: "button", class: css, onclick: async event => {
      const button = event.currentTarget;
      button.disabled = true;
      try { await fn(); } catch (err) { msg(err.message, true); } finally { button.disabled = false; }
    }}, text);
  }

  function heading(title, content) {
    return h("section", {class: "panel"}, h("h2", {}, title), content);
  }

  function kv(pairs) {
    return h("dl", {class: "kv"}, pairs.map(([k, v]) => [h("dt", {}, k), h("dd", {}, v ?? "—")]));
  }

  function table(headers, rows) {
    return h("div", {class: "table-wrap"}, h("table", {},
      h("thead", {}, h("tr", {}, headers.map(t => h("th", {scope: "col"}, t)))),
      h("tbody", {}, rows.map(row => h("tr", {}, row.map(v => h("td", {}, v)))))));
  }

  function optSelect(options, selected, attrs = {}) {
    const select = h("select", attrs, options.map(([code, text]) => h("option", {value: code}, text)));
    select.value = selected;
    return select;
  }

  const field = (title, input) => h("label", {class: "field"}, title, input);
  const link = (text, href, attr = {}) => h("a", {href, ...attr}, text);
  const pane = (...nodes) => h("div", {class: "stack"}, nodes);

  function movement(action, campaign, snap, options = {}) {
    return act(async () => {
      const startNight = campaign === "night" && ["start", "resume"].includes(action);
      if (startNight) {
        const n = state.settings.night;
        if (!window.confirm(`Lancer la session NIGHT_PRODUCTION sur secteur ?\n${n.continuous ? "En continu jusqu’à la fin de la file" : `${n.hours} h maximum, ${num(n.max_images)} images`} · ${n.max_gib} Gio.`)) return;
      }
      await api("/control", {action, campaign, confirm_night: startNight});
      msg(action === "pause" ? "Pause demandée après l’image en cours." :
          action === "stop" ? "Arrêt demandé après l’image en cours." : "Session lancée.");
      await render();
    }, options.css, options.text, {disabled: options.disabled});
  }

  function controls(snap, campaign, includeStart = true) {
    const shown = snap.campaigns.find(c => c.id === campaign);
    return h("div", {class: "actions"},
      includeStart && movement("start", campaign, snap,
        {css: "primary", text: campaign === "night" ? "Démarrer NIGHT_PRODUCTION" : "Démarrer",
          disabled: snap.active || (shown && !shown.remaining)}),
      movement("pause", campaign, snap, {text: "Mettre en pause", disabled: !snap.active}),
      movement("resume", campaign, snap, {text: "Reprendre",
        disabled: snap.active || !snap.campaign_session || (shown && !shown.remaining)}),
      movement("stop", campaign, snap, {text: "Arrêter", disabled: !snap.active}));
  }

  const numberInput = (name, value, attrs = {}) => h("input", {name, type: "number", value, ...attrs});
  const readNumber = (form, name) => Number(form.elements[name].value);
  const campaignPick = (snapshot, value, onchange) => optSelect(snapshot.campaigns.map(c => [
    c.id, c.label + (c.purpose === "custom" ? ` · ${c.total} images` : "")
  ]), value, {onchange});

  async function home() {
    const [snap, gallery] = await Promise.all([api("/snapshot"), api("/gallery?category=silhouette")]);
    const heroImage = gallery.images.find(image => image.status !== "Rejected");
    const n = state.settings.night;
    const limit = state.settings.capacity;
    const t = snap.totals;
    const g = snap.hardware;
    const nightActive = snap.active && snap.session?.campaign === "night";
    const hero = h("section", {class: "hero"},
      heroImage && h("img", {src: `/api/image/${heroImage.id}`, alt: ""}),
      h("div", {class: "hero-content"},
        h("div", {class: "eyebrow"}, nightActive ? label(snap.session.state) : "Session nocturne"),
        h("h2", {}, "NIGHT_PRODUCTION"),
        h("p", {}, `${num(t.remaining)} références en attente pour ${num(snap.coverage.length)} essences. La file alterne les essences et donne la priorité aux catégories encore à couvrir.`),
        controls(snap, "night"),
        h("small", {}, `${n.continuous ? "En continu jusqu’à la fin de la file" : `${n.hours} h · plafond ${num(n.max_images)} images`} · ${n.max_gib} Gio`
          + (limit && !n.continuous ? ` · estimation ${num(limit.images)} images` : ""))));
    const metrics = h("div", {class: "metrics"},
      [["Objectif nocturne", t.total], ["Générées", t.generated], ["Sélectionnées", t.selected],
       ["Rejetées", t.rejected], ["Restantes", t.remaining], ["Erreurs", t.failed]].map(([s, v]) =>
        h("div", {class: "metric"}, h("small", {}, s), h("strong", {}, num(v ?? 0)))),
      h("div", {class: "metric"}, h("small", {}, "Progression"), h("strong", {}, `${num(100 * (t.generated ?? 0) / (t.total || 1), 1)} %`)),
      h("div", {class: "metric"}, h("small", {}, "Temps estimé pour la file"), h("strong", {}, delta(snap.eta_s))));
    return [hero, metrics, h("div", {class: "two-col"},
      heading("Progression par espèce", snap.coverage.length ? snap.coverage.map(row =>
        h("div", {class: "bar-line"}, h("span", {}, taxon(row.species)),
          h("progress", {max: row.total, value: row.generated, "aria-label": taxon(row.species)}),
          h("small", {}, `${row.generated}/${row.total}`))) : h("p", {class: "empty"}, "La file nocturne se prépare au premier lancement.")),
      pane(heading("Carte graphique et stockage", kv([
        ["GPU", g.gpu], ["Charge GPU", g.gpu_pct == null ? "—" : `${num(g.gpu_pct)} %`],
        ["VRAM", g.vram_mib == null ? "—" : `${num(g.vram_mib / 1024, 1)} / ${num(g.vram_total_mib / 1024, 1)} Gio`],
        ["Température", g.temp_c == null ? "—" : `${num(g.temp_c, 1)} °C`],
        ["RAM disponible", `${num(g.ram_available_gib, 1)} Gio`],
        ["Espace libre", `${num(g.disk_free_gib, 1)} Gio`],
        ["Alimentation", g.ac === true ? "Secteur" : g.ac === false ? "Batterie" : "Indéterminée"],
        ["Modèle", state.models[snap.running?.model ?? state.settings.model]?.label],
        ["Temps moyen", t.average_s == null ? (limit ? `${num(limit.seconds_per_image, 1)} s au test` : "—")
          : `${num(t.average_s, 1)} s`]
      ])), heading("Dernière session", snap.session ? [
        kv([["État", label(snap.session.state)], ["Démarrée", when(snap.session.started_at)], ["Motif", snap.session.reason]]),
        snap.session.report && h("div", {class: "actions"}, link("Ouvrir le rapport", `/api/reports/${snap.session.id}`, {target: "_blank", rel: "noopener"}))
      ] : h("p", {class: "empty"}, "Aucune session enregistrée."))))];
  }

  async function catalogPage() {
    return h("div", {class: "collection"}, Object.values(state.species).map(p =>
      h("article", {class: "tile"},
        h("h2", {}, p.common), h("p", {class: "scientific"}, p.scientific),
        h("p", {}, p.biome),
        h("p", {class: "muted"}, p.benchmark_only ? "Benchmark et couverture ciblée" :
          `${Object.values(p.quotas).reduce((a, b) => a + b, 0)} images planifiées`),
        h("details", {}, h("summary", {}, "Fiche importée"),
          h("p", {}, p.dimensions), h("p", {class: "muted"}, p.asset_id),
          Object.entries(p.anatomy).map(([k, v]) => h("p", {},
            typeof v === "string" ? v : v.botany + " " + v.art_direction)),
          h("p", {class: "muted"}, p.source.path)))));
  }

  function checkList(title, name, values, selected = []) {
    return h("fieldset", {}, h("legend", {}, title), h("div", {class: "checks"},
      values.map(([key, text]) => h("label", {},
        h("input", {type: "checkbox", name, value: key, checked: selected.includes(key)}), text))));
  }

  function makePlan() {
    const form = h("form", {class: "stack"});
    form.append(h("div", {class: "two-col"},
      checkList("Espèces", "species", Object.values(state.species).map(p => [p.id, p.common]), Object.keys(state.species)),
      checkList("Catégories", "categories", Object.keys(state.catalog.categories).map(s => [s, cat(s)]),
        Object.keys(state.catalog.categories))));
    form.append(h("div", {class: "form-grid"},
      field("Images par espèce et catégorie", numberInput("count", 1, {min: 1, max: 400, required: true})),
      field("Modèle", optSelect(Object.entries(state.models).filter(([, m]) => m.installed).map(([id, m]) => [id, m.label]),
        state.settings.model, {name: "model"})),
      field("Profil", optSelect([["FAST", "FAST"], ["QUALITY", "QUALITY"]], "QUALITY", {name: "profile"})),
      field("Largeur personnalisée", numberInput("width", null, {placeholder: "Cadrage automatique", min: 512, max: 1536, step: 64})),
      field("Hauteur personnalisée", numberInput("height", null, {placeholder: "Cadrage automatique", min: 512, max: 1536, step: 64})),
      h("div", {class: "actions"}, h("button", {class: "primary", type: "submit"}, "Préparer le lot"))));
    form.append(h("label", {class: "muted"}, h("input", {type: "checkbox", name: "use_drafts"}), " Enrichir avec les brouillons locaux disponibles"));
    form.addEventListener("submit", async e => {
      e.preventDefault();
      const data = new FormData(form);
      const width = Number(data.get("width"));
      const height = Number(data.get("height"));
      try {
        const result = await api("/plan", {species: data.getAll("species"), categories: data.getAll("categories"),
          count: Number(data.get("count")), model: data.get("model"), profile: data.get("profile"), use_drafts: data.has("use_drafts"),
          resolution: width || height ? [width, height] : null});
        state.campaign = result.campaign;
        state.queueOffset = 0;
        msg(`${result.count} tâches enregistrées. Le lot est prêt.`);
        await render();
      } catch (err) { msg(err.message, true); }
    });
    return form;
  }

  function pagination(offset, size, total, select) {
    return h("div", {class: "pagination"},
      h("small", {}, total ? `${num(offset + 1)}–${num(Math.min(total, offset + size))} / ${num(total)}` : "0 résultat"),
      act(() => select(offset - size), "", "Précédent", {disabled: offset === 0}),
      act(() => select(offset + size), "", "Suivant", {disabled: offset + size >= total}));
  }

  async function queuePage() {
    const snap = await api(`/snapshot?campaign=${encodeURIComponent(state.campaign)}`);
    const list = await api(`/queue?campaign=${encodeURIComponent(state.campaign)}&offset=${state.queueOffset}`);
    const picker = campaignPick(snap, state.campaign, event => {
      state.campaign = event.target.value;
      state.queueOffset = 0;
      render();
    });
    return pane(heading("Campagne", [field("File", picker), controls(snap, state.campaign),
      snap.active && h("p", {class: "muted"}, `Session active · ${label(snap.session.state)} · ${snap.session.campaign}`)]),
      heading("Tâches", [table(["Espèce", "Catégorie", "Résolution", "Modèle", "État"], list.jobs.map(row =>
        [taxon(row.species), cat(row.category), `${row.width} × ${row.height}`, row.model,
          h("span", {title: row.detail}, label(row.status))])),
      pagination(state.queueOffset, 30, list.totals.total, next => {state.queueOffset = next; return render();})]),
      heading("Nouveau lot", makePlan()));
  }

  async function preview(image) {
    const detail = await api(`/image/${image.id}/detail`);
    const buttons = Object.entries({select: "Sélectionner", keep: "Conserver", review: "À examiner", reject: "Rejeter"})
      .map(([action, text]) => act(async () => {
        await api(`/image/${image.id}/review`, {action});
        msg(`${text} · ${image.id}`);
        await preview(image);
        await render();
      }, action === "select" ? "primary" : "", text));
    if (detail.status === "Selected") {
      buttons.push(...[2048, 4096].map(edge => act(async () => {
        const result = await api(`/image/${image.id}/upscale`, {edge});
        msg(result.path);
      }, "", edge === 2048 ? "ULTRA 2K" : "ULTRA 4K")));
    }
    const vision = detail.multimodal ? JSON.parse(detail.multimodal) : null;
    const variations = state.models["flux-klein-fp8"]?.installed ? h("details", {},
      h("summary", {}, "Préparer une variation FLUX.2"),
      field("Modification à apporter", h("input", {id: "variation-instruction", placeholder: "Éclairage plus diffus…", maxlength: 1800})),
      h("div", {class: "actions"}, act(async () => {
        const instruction = document.querySelector("#variation-instruction").value.trim();
        if (!instruction) throw new Error("Indiquer la modification souhaitée.");
        const result = await api(`/image/${image.id}/variation`, {instruction});
        state.campaign = result.campaign;
        state.queueOffset = 0;
        modal.close();
        location.hash = "#file";
      }, "", "Préparer le lot de variation"))) : null;
    document.querySelector("#preview-body").replaceChildren(h("div", {class: "preview-layout"},
      h("img", {src: `/api/image/${image.id}`, alt: `${taxon(image.species)} · ${cat(image.category)}`}),
      h("div", {}, h("h2", {id: "preview-title"}, `${taxon(image.species)} · ${cat(image.category)}`),
        kv([["Type", kindLabels[detail.kind]], ["État", label(detail.status)], ["Résolution", dims(detail)],
          ["Modèle", detail.model], ["Seed", detail.seed], ["Score technique", num(detail.quality)],
          ["Contrôle", detail.review?.replaceAll("_", " ")] ]),
        h("p", {}, detail.flags.join(" · ")), h("div", {class: "actions"}, buttons), variations,
        vision && h("details", {}, h("summary", {}, "Analyse multimodale indicative"), h("p", {}, vision.description),
          h("p", {}, vision.anomalies?.join(" · "))),
        h("details", {}, h("summary", {}, "Prompt et métadonnées"), h("p", {}, detail.prompt),
          h("p", {}, h("code", {}, detail.path))),
        h("p", {}, link("Ouvrir le PNG original", `/api/image/${image.id}`, {target: "_blank", rel: "noopener"})))));
    if (!modal.open) modal.showModal();
  }

  function galleryFilters(snapshot) {
    const form = h("form", {class: "toolbar", onchange: e => {
      if (e.target.name === "dims" || e.target.name === "score") return;
      form.requestSubmit();
    }});
    const filter = (title, name, options) => field(title, optSelect([["", "Tous"]].concat(options), state.filters[name] || "", {name}));
    form.append(filter("Espèce", "species", Object.values(state.species).map(p => [p.id, p.common])),
      filter("Catégorie", "category", Object.keys(state.catalog.categories).map(c => [c, cat(c)])),
      filter("Modèle", "model", Object.entries(state.models).map(([id, m]) => [id, m.label])),
      filter("État", "state", ["Completed", "Selected", "Rejected"].map(s => [s, label(s)])),
      filter("Type", "kind", Object.entries(kindLabels)),
      filter("Campagne", "campaign", snapshot.campaigns.map(c => [c.id, c.label])),
      field("Dimensions", h("input", {name: "dims", placeholder: "1024×1024", value: state.filters.dims, size: 10})),
      field("Score technique minimal", numberInput("score", state.filters.score || 0, {min: 0, max: 100})),
      h("button", {type: "submit"}, "Filtrer"));
    form.addEventListener("submit", async event => {
      event.preventDefault();
      state.filters = Object.fromEntries(new FormData(form));
      state.galleryOffset = 0;
      await render();
    });
    return form;
  }

  async function galleryPage() {
    const query = new URLSearchParams({...state.filters, offset: state.galleryOffset});
    const [snap, result] = await Promise.all([api("/snapshot"), api("/gallery?" + query)]);
    const exportButtons = h("div", {class: "actions narrow"},
      act(async () => {
        const payload = {species: state.filters.species || null, campaign: state.filters.campaign || null};
        const result = await api("/select", payload, 180);
        msg(`${num(result.selected)} références ajoutées à la sélection.`);
        await render();
      }, "", "Sélection diversifiée"),
      act(async () => {
        const result = await api("/export", {species: state.filters.species || null});
        msg(`Planches exportées dans ${result.path}`);
      }, "", "Exporter les références"));
    return pane(heading("Filtres", [galleryFilters(snap), exportButtons]),
      result.images.length ? h("div", {class: "gallery"}, result.images.map(image =>
        act(() => preview(image), "photo", [
          h("img", {src: `/api/image/${image.id}?thumb=true`, alt: `${taxon(image.species)} · ${cat(image.category)}`, loading: "lazy"}),
          h("span", {}, taxon(image.species), h("small", {}, cat(image.category)),
            h("small", {class: image.status === "Rejected" ? "rejected" : ""}, `${label(image.status)} · ${dims(image)}`))
        ]))) : h("p", {class: "empty"}, "Aucune image avec ces filtres."),
      pagination(state.galleryOffset, 24, result.total, next => {state.galleryOffset = next; return render();}));
  }

  async function modelsPage() {
    return h("div", {class: "collection"}, Object.values(state.models).map(m => h("article", {class: "tile"},
      h("h2", {}, m.label), h("p", {}, m.installed ? "Poids disponibles localement" : "Poids à installer"),
      h("p", {class: "muted"}, m.license), h("p", {}, h("code", {}, m.diffusion)),
      h("p", {}, h("code", {}, m.encoder)), h("p", {}, h("code", {}, m.vae)),
      h("p", {}, link("Fiche du modèle", m.source, {target: "_blank", rel: "noopener"})))));
  }

  async function workflowsPage() {
    const wfs = [...new Set(Object.values(state.models).map(m => m.workflow))];
    return pane(wfs.map(name => heading(name, [
      h("p", {class: "muted"}, "Graphe API utilisé par l’orchestrateur."),
      h("div", {class: "actions"}, link("Télécharger le JSON local", `/api/workflows/${encodeURIComponent(name)}`, {class: "button"}))])),
      heading("ComfyUI", h("div", {class: "actions narrow"},
        act(async () => {
          const result = await api("/backend", {});
          window.location.href = result.url;
        }, "", "Ouvrir ComfyUI"))));
  }

  async function performancePage() {
    const [sessions, snap] = await Promise.all([api("/sessions"), api("/snapshot")]);
    const start = act(async () => {
      const result = await api("/benchmark", {});
      msg(`Benchmark lancé · ${result.count} tâches · ${result.session}`);
      await render();
    }, "primary", "Lancer le benchmark du chêne", {disabled: snap.active});
    return pane(heading("Benchmark", h("div", {class: "actions narrow"}, start)),
      heading("Sessions mesurées", [table(
        ["Début", "Campagne", "État", "Images", "Médiane", "VRAM pic", "Température pic", "Rapport"],
        sessions.map(s => [when(s.started_at), s.label, label(s.state), num(s.metrics?.generated_in_session),
          s.metrics?.timings?.median ? `${num(s.metrics.timings.median, 2)} s` : "—",
          s.metrics?.peak_vram_mib ? `${num(s.metrics.peak_vram_mib / 1024, 2)} Gio` : "—",
          s.metrics?.peak_temp_c ? `${num(s.metrics.peak_temp_c, 1)} °C` : "—",
          s.report ? link("Ouvrir", `/api/reports/${s.id}`, {target: "_blank", rel: "noopener"}) : "—"]))]));
  }

  async function settingsPage() {
    const limits = state.settings.night;
    const labels = {hours: "Durée maximale (h)", max_images: "Nombre maximal d’images", max_gib: "Quota par session (Gio)",
      min_free_gib: "Espace libre minimal (Gio)", soft_c: "Température de pause (°C)", resume_c: "Température de reprise (°C)",
      hard_c: "Température d’arrêt (°C)", max_cooldowns: "Pauses thermiques maximales",
      cooldown_seconds: "Délai de refroidissement (s)", sample_seconds: "Intervalle de mesure (s)", rest_seconds: "Repos après une image (s)"};
    if (limits.continuous) {
      for (const name of ["hours", "max_images", "max_cooldowns", "cooldown_seconds"]) delete labels[name];
      labels.soft_c = "Début de la régulation (°C)";
      labels.hard_c = "Seuil de cadence minimale (°C)";
      labels.resume_c = "Température de reprise (°C)";
    }
    const form = h("form", {class: "stack"},
      h("div", {class: "form-grid"}, Object.entries(labels).map(([code, title]) => field(title,
        numberInput(code, limits[code], {min: 0, step: "any", required: true})))),
      h("div", {class: "actions"}, h("button", {type: "submit", class: "primary"}, "Enregistrer les limites")));
    form.addEventListener("submit", async event => {
      event.preventDefault();
      try {
        await api("/settings", Object.fromEntries(Object.keys(labels).map(code => [code, readNumber(form, code)])));
        state.settings = await api("/settings");
        msg("Limites enregistrées pour la prochaine session.");
      } catch (err) { msg(err.message, true); }
    });
    return pane(heading("NIGHT_PRODUCTION", form),
      heading("Services", [
        kv([["Alimentation", limits.require_ac ? "Secteur requis" : "Secteur facultatif"],
          ["Veille système", limits.prevent_sleep ? "Maintien temporaire pendant la session" : "Comportement Windows"],
          ["Mode nocturne", limits.continuous ? "En continu · cadence adaptative" : "Session limitée"],
          ["ComfyUI", `127.0.0.1:${state.settings.comfy_port}`]]),
        h("div", {class: "actions"}, act(async () => {
          if (!window.confirm("Fermer les services EVORIA après l’image en cours ?")) return;
          await api("/control", {action: "shutdown"});
          msg("Fermeture demandée. Relancer START_FACTORY.bat pour rouvrir l’interface.");
        }, "", "Fermer la Factory"))]));
  }

  const views = {accueil: home, catalogue: catalogPage, file: queuePage, galerie: galleryPage,
    modeles: modelsPage, workflows: workflowsPage, performances: performancePage, parametres: settingsPage};
  async function render() {
    const name = location.hash.slice(1);
    const page = pages[name] ? name : "accueil";
    const serial = ++state.serial;
    state.page = page;
    document.querySelector("#title").textContent = pages[page];
    for (const a of document.querySelectorAll("nav a")) {
      if (a.dataset.page === page) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    }
    const connection = document.querySelector("#connection");
    try {
      if (!state.catalog) {
        [state.catalog, state.models, state.settings] = await Promise.all([api("/catalog"), api("/models"), api("/settings")]);
        state.species = Object.fromEntries(state.catalog.species.map(row => [row.id, row]));
      }
      const output = await views[page]();
      if (serial !== state.serial) return;
      view.replaceChildren(...[output].flat());
      connection.classList.remove("offline");
      connection.lastElementChild.textContent = "Poste connecté";
    } catch (err) {
      if (serial !== state.serial) return;
      connection.classList.add("offline");
      connection.lastElementChild.textContent = "Données indisponibles";
      msg(err.message, true);
    } finally {
      view.setAttribute("aria-busy", "false");
    }
  }
  window.addEventListener("hashchange", () => {if (modal.open) modal.close(); msg(""); render();});
  window.setInterval(() => {
    if (document.hidden || modal.open || document.activeElement?.matches("button,input,select")) return;
    if (["accueil", "performances"].includes(state.page)) render();
  }, 5000);
  render();
})();
