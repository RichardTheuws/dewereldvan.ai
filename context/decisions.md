# Architectuur Beslissingen

## Format
Elke beslissing bevat: **Context** (waarom kiezen), **Beslissing** (wat), **Alternatieven**
(afgewezen + reden), **Gevolgen** (impact).

---

## [2026-10-16] De voordeur helpt eerst de zoekende bezoeker, en werft pas daarna (PRD voordeur)

**Context**: na de intro landde elke bezoeker op een aanmeldpagina; makers/events/nieuws stonden er niet.
Sinds de hub-PRD is de hoofdmaatstaf "aanvragen van buiten" — die komen van zoekende bezoekers.

**Beslissing**: één voordeur, volgorde vraag+zoeken → makers → events → nieuws → "Sta erin" (werven).
Zoeken zonder AI (`/zoek`). Richard akkoord 2026-10-16.

**Alternatieven**:
- Twee aparte voordeuren: afgewezen — keuzemenu bij binnenkomst, dubbel onderhoud.
- Concierge open voor bezoekers: afgewezen — betaalde AI voor anon is uitgesloten.
- Alleen knoppen herschikken: afgewezen — de content staat dan nog steeds niet op de voordeur.

**Gevolgen**: de demo blijft, maar onderaan. Doorklik vanaf de voordeur wordt apart geteld.

## [2026-10-16] Nieuws-curatie keurt het zekere automatisch goed (zoals de agenda)

**Context**: elk AI-nieuwsitem vroeg handmatige goedkeuring; die bleef sinds juli uit → 106 items in de
wachtrij, `/nieuws` oogde verlaten voor nieuwe bezoekers. De agenda-curatie keurt al automatisch goed
vanaf confidence 85 en werkt zonder omkijken.

**Beslissing**: nieuws met relevantie ≥ 85 en een echte bron-URL gaat direct live; daaronder blijft het
een voorstel (mens-in-de-lus voor twijfel). Richard akkoord 2026-10-16.

**Alternatieven**:
- Alles automatisch: afgewezen — twijfelgevallen horen langs een mens.
- Handmatig houden: afgewezen — bewezen niet vol te houden (op-last), de site raakt verweesd.

**Gevolgen**: de wekelijkse briefing vult zich vanzelf; de admin-push meldt live + wachtend.

## [2026-10-16] De hub wordt een opt-in publieke gids: vindbaar voor opdrachtgevers én AI (PRD hub)

**Context**: live-data 2026-10-16 — 24 leden, geen aanwas sinds augustus, laatste mens-login 8 aug, 7
openbare profielen, 0 verbindingen. Wie op de hub staat krijgt niets terug (geen leads, backlinks,
statistieken of AI-vindbaarheid). Richard: het moet de plek worden waar elk AI-bureau, elke trainer en
developer op wíl staan.

**Beslissing**: de noordster wordt bijgesteld (§6 van `docs/vision/01-noordster.md` verwierp een publieke
directory). De hub wordt een **publieke gids van wie er zelf voor kiest** (opt-in), met als belofte "je wordt
gevonden door opdrachtgevers én AI-assistenten, en je ziet dat het werkt". Fase 1: aanvraag-formulier voor
bezoekers (nul AI, Turnstile), AI-leesbaarheid (`llms.txt`, `/makers.json`, anonieme read-only MCP, rijkere
JSON-LD, dofollow eigen site), overzichtspagina's per discipline/regio, en een vindbaarheids-dashboard met
AI-steekproef. Hoofd-maatstaf: aanvragen van buiten per maand.

**Alternatieven**:
- Default openbaar: afgewezen — breekt de privacy-invariant.
- Vooraf vullen met gevonden bureaus: afgewezen — AVG + ethiekregels (niemand zonder toestemming).
- Betaalde/uitgelichte plekken: afgewezen — onafhankelijkheid is het verkoopargument.
- Eerst bureau-profielen: uitgesteld naar fase 2 — zonder terugkoppeling heeft een bureau er niets aan.

**Gevolgen**: aanvragen worden bezorgd via `notify()` (geen e-mail, bestaand besluit blijft); het lid
antwoordt zelf per mail. Na fase 1 een persoonlijke uitnodigingsronde. PRD: `docs/PRD-hub.md`.

## [2026-07-11] Sectie-niveau zichtbaarheid via `public_sections`, geen derde enum-waarde (PRD zichtbaarheid-secties)

**Context**: "Alleen leden" (default) dekt al "helemaal niet in het publieke deel". Wat ontbrak: publiek
aanwezig zijn met alleen specifieke info. Vraag van leden die wél vindbaar willen zijn maar niet alles
willen tonen. Granulariteit gekozen: **sectie-niveau** (2026-07-11).

**Beslissing**: houd de binaire `Visibility` (members/public) en voeg **één veld** `Profile.public_sections`
(JSON) toe dat bij `public` bepaalt welke blokken (bio/makes/needs/open_to) een **bezoeker** ziet.
Naam+discipline+foto = altijd-publieke basiskaart; leden zien altijd alles. `None` = volledig publiek
(legacy, nul regressie). Poort blijft één bron (`visibility.py`), inclusief anti-lek op discovery-filters +
meta/sitemap. PRD: `docs/PRD-zichtbaarheid-secties.md` (DRAFT).

**Alternatieven**:
- Derde `Visibility`-enum-waarde ("beperkt"): afgewezen — `public` + `public_sections` is simpeler en
  raakt de bestaande poort niet.
- Per-item/per-veld slotjes: afgewezen — UX-explosie + op-last, botst met lage-op-last-mandaat.
- Vast "visitekaartje" (naam+discipline+foto, rest besloten): afgewezen — lid kan niet kiezen wélke info.

**Gevolgen**: de discovery-query wordt kijker-bewust (bezoeker matcht alleen op publieke blokken) —
het subtielste stuk; discipline (grove categorie) blijft basiskaart óók als offering-details besloten zijn.
Consent-tekst spiegelt de aangevinkte blokken.

## [2026-07-10] Samenkomen via de agent — interesse-graaf eerst, locatie grof+opt-in (PRD samenkomen)

**Context**: leden willen makkelijker contact, meer van elkaars werk zien, en fysiek samenkomen —
o.a. via een "absurd toffe datumprikker" met eventueel auto-selectie van geïnteresseerden binnen
50 km. Codebase-audit (2026-07-10): de agent-shell (Concierge), de interesse-graaf (`graph_service`,
gedeelde tools/tags), agenda+RSVP+curatie, de race-veilige `idea_service.vote()`-savepoint en de
htmx-RSVP-strip bestaan al; er is géén datumprikker, géén per-lid locatie, géén geo-lib.

**Beslissing**: één module **"Samenkomen"** in twee fasen, in de concierge (geen losse pagina).
(1) Datumprikker als concierge-act: `Gathering`/`GatheringDate`/`GatheringVote` (upsert-per-lid+datum,
savepoint-race-veilig), auto-selectie via de **interesse-graaf** (nul locatie nodig), en de winnende
datum **klapt samen tot een gewoon agenda-event** (`Post` + `EventAttendance`) → nul nieuwe
event-infra downstream. (2) "Dichtbij": **grof + opt-in** locatie (postcode-gebied/gemeente, nóóit
exact adres, default uit), on-platform PC2→coördinaat-tabel + haversine (geen externe geocoding),
afstand in banden. Contact wordt **lichter via de agent** (intro→accept→e-mail blijft; de Concierge
kauwt de intro voor en verstuurt in één klik) — **geen DM-inbox**. PRD: `docs/PRD-samenkomen.md` (DRAFT).

**Alternatieven**:
- Geo-first (50 km als kern): afgewezen — geblokkeerd op privacy-beleid en zonder samenkomst-oppervlak
  betekenisloos; de interesse-graaf levert "auto-selectie" al zonder locatie.
- Volwaardige DM/chat-inbox: afgewezen — structurele moderatie- en op-last botst met het
  lage-op-last-mandaat; intro→accept + agent-bemiddeling geeft "makkelijk contact" zonder inbox.
- Losse Doodle-achtige datumprikker-pagina: afgewezen — kaal formulier = regressie per ervaringsmandaat;
  moet in de concierge leven en oplossen in het echte event-model.
- Exact-adres/straat-locatie of externe geocoding-service: afgewezen — onnodige PII/AVG-last; grof
  PC2-middelpunt in-repo volstaat voor "~40 km".

**Gevolgen**: fase 1 is niet-geblokkeerd en bouwt volledig op bestaande patronen; fase 2 vergt één
migratie + opt-in-veld en degradeert netjes (leden zonder locatie doen volwaardig mee via de graaf).
Locatie erft de bestaande zichtbaarheids-poort; besloten profielen nooit op afstand vindbaar.

**Update (2026-07-10, fase 1 = v0.104.0, fase 2 = v0.105.0, beide LIVE):** beide fasen gebouwd,
getest, browser-geverifieerd en gedeployed. **LEARNING (geodata-pad)**: de in-repo PC2→coördinaat-tabel
staat in `app/geodata/`, **NIET** `app/data/` — dat laatste pad wordt in productie door het
`outbox:/app/data`-named-volume overschaduwd, dus een daar gebakken bestand is er runtime niet. Elke
read-only in-repo dataset hoort buiten `/app/data`.

## [2026-07-08] Maker-expressie via scene, niet via vrije styling (PRD maker-podium)

**Context**: de virale "animated 3D websites"-workflow (AI-video-assets + scroll-scrub, geen WebGL) is
door onze doelgroep zelf uitvoerbaar; Richard wil dat het portfolio aansluit bij de maker en dat we
leden de prompts/tools tonen. Tegelijk is de styleguide hard: één kosmische look, geen tweede.

**Beslissing**: expressie loopt via een **begrensd maker-podium** — de cover krijgt een derde stand
(`scene`: scroll-gescrubde AI-video op de bestaande hero-video-upload) en een publieke **scene-gids**
met kopieerbare prompts leert leden de pipeline; later sandboxed embeds (click-to-activate) voor echt
interactief werk. PRD: `docs/PRD-maker-podium.md` (DRAFT).

**Alternatieven**:
- Vrije profiel-styling (fonts/kleuren/layouts): afgewezen — breekt "geen tweede look" en wordt een
  moderatie- en veiligheidsput.
- Three.js/WebGL + JS-buildpipeline: afgewezen — het effect kan zonder; blijvende op-last.
- Niets doen: afgewezen — generiek portfolio voor een makers-doelgroep is een gemiste kernbelofte.

**Gevolgen**: hergebruik van cover-video-upload, reveal-motor, nudge- en embed-allowlist-patronen
(AUGMENT); scrub-JS en `cover_mode`-migratie zijn het enige netto-nieuwe; anon blijft nul-AI-kosten.

---

## [2026-06-22] Launch: apex `dewereldvan.ai` serveert het platform + wachtlijst-omzetting

**Context**: de pivot (A→D + showcase inc. 1-4 + discovery-op-discipline) is compleet; het platform is
productiewaardig. De apex stond nog op de transitionele teaser-wachtlijst. Richard gaf expliciet groen
licht voor de launch én de omzetting.

**Beslissing**:
1. **Apex-cut-over via de bestaande app-tunnel** (geen nieuwe stack): de `dewereldvan-app`-tunnel kreeg
   apex+www als public-hostname (CF-API) vóór de DNS-flip → geen 404-venster; daarna apex+www-CNAME's naar
   de app-tunnel. `app.dewereldvan.ai` blijft óók serveren.
2. **Canonical = de apex**: `BASE_URL`/`MCP_BASE_URL` → `https://dewereldvan.ai`. Bewust beide hostnames live
   houden zodat bestaande magic-links en MCP-tokens (op `app.…`) niet breken.
3. **Wachtlijst → `member` als `pending`** (niet auto-approved, niet als losse tabel): de net-nieuwe
   adressen komen in de review-queue; welkom heten triggert de bestaande approval→welkomstmail = de
   menselijk-gecontroleerde launch-uitnodiging. Eén-voor-één, geen massamail.

**Alternatieven**:
- App-stack apex zelf laten serveren / nieuwe tunnel: afgewezen — onnodig; de app-tunnel kan meerdere hostnames.
- `BASE_URL` op `app.…` houden: afgewezen — de bare domain hoort het product te zijn (canonical/SEO).
- Wachtlijst auto-approven: afgewezen — presumptuous (ze bouwden geen profiel/gaven geen accountconsent).
- Mass launch-mail naar de wachtlijst: afgewezen — botst met de notificatie-filosofie ("geen e-mail behalve
  magic-link") en is externe outreach; de approval-flow regelt het per persoon.
- Wachtlijst in een aparte tabel bewaren: afgewezen — de queue-reuse is eleganter en verliest niets.

**Gevolgen**: `dewereldvan.ai` is live met het volledige platform; teaser buiten dienst (volume bewaard).
Open follow-up: hero-copy zegt nog "besloten" (pivot = open) → fixen; optioneel www→apex 301.

---

## [2026-06-22] Pivot: open multidisciplinair maker-platform met showcase (poort filtert spam, niet mensen)

**Context**: dewereldvan.ai ontstond uit één WhatsApp-groep, maar moet iedereen verwelkomen die er
"op wil en hoort". Richards expliciete eis: een open platform voor álle AI-disciplines om werk te
tonen en te verbinden — mét approval tegen spam, maar **zonder mensen te schofferen door ze als "niet
geschikt" te kwalificeren**.

**Beslissing**: drie keuzes vastgelegd (door Richard bevestigd):
1. **Wie hoort erbij** = iedereen met **AI-affiniteit** (alle disciplines: coders, trainers, audio/
   video, design, research, beleid, nieuwsgierigen). Thema = AI, géén prestige-lat.
   **Positionerings-pivot (2026-06-28):** de oude framing "scherpste/meest vooruitstrevende AI-makers"
   is nu óók als *toon* losgelaten — niet alleen als toegangscriterium. We positioneren niemand "hoog"
   of exclusief; overal straalt een **open, welcoming** community uit (van beginner tot expert, alle
   disciplines). Het "verbazen"-mandaat blijft, maar gaat over de *ervaring*, niet over status. Elite-
   copy verwijderd uit homepage/leden-SEO, de AI-system-prompts (concierge, /proef, nieuws, tool-review,
   knowledge) en de mandaten (CLAUDE.md, STYLEGUIDE).
2. **Toegangsmodel** = de poort **filtert spam, niet mensen**. Lidmaatschap losgekoppeld van oordeel:
   AI-spam-triage (alleen spam-likelihood, nooit prestige) → **auto-welkom** voor echte makers, alleen
   twijfel/spam in Richards review-queue. Genadige toestanden (welkom · "we kijken even mee" · stil-
   niet-geactiveerd mét recovery); **nooit** "niet geschikt".
3. **Showcase als spil** = het profiel wordt een agent-gebouwde, multidisciplinaire etalage van echt
   werk in native vorm (project/workshop/video-showreel/audio/galerij/writing), via één **typed werk-
   item-model** (generalisatie van `Offering`, geen herbouw) + oEmbed-embeds. De showcase ís tegelijk
   het anti-spam-signaal (effort-as-signal).

PRD: `docs/PRD-open-showcase.md` (v0.1.0, APPROVAL PENDING). Fasering A (toegang herframen) → B (AI-
spam-triage + auto-welkom) → C (showcase-generalisatie, video/audio eerst) → D (discipline-facet +
discovery).

**Alternatieven**:
- Besloten/invite-only houden: afgewezen — botst met "iedereen die er op wil en hoort".
- Echt iedereen, geen thema-grens: afgewezen — verwatert de AI-niche en de waarde per maker.
- Praktiserende-AI-mensen-lat: afgewezen — brengt de "ben ik serieus genoeg?"-drempel terug die juist weg moet.
- Binaire mens-keurt-mens approval houden: afgewezen — dát is het oordeel dat schoffeert.
- Vaste profiel-secties per discipline (i.p.v. typed werk-item): afgewezen — rigide, hoge onderhoudslast, sluit nieuwe disciplines buiten.

**Gevolgen**: additieve datamodel-impact (`Offering.kind`+embed, discipline-facet, triage-status),
geen herbouw. Verbreedt instroom; migreert niets weg (teaser-wachtlijst + bestaande leden ongemoeid).
Vereist Turnstile op registratie + de triage als eerste zeef. Vervangt de visie-/toegang-delen van
`docs/PRD.md` (v0.1.0).

---

## [2026-06-21] Bezoeker-AI-ervaring met harde €50/week kosten-cap

**Context**: De showcase moet niet-leden de kracht van AI laten *ervaren*, niet erover laten lezen.
Richard staat een klein marketingbudget toe (€50/week aan AI-calls voor gewone bezoekers, excl.
leden-acties) maar heeft **geen buffer voor kosten-uitloop** (solo, mantelzorg). 4 visie-subteams
(`docs/vision/01-04`) leverden de richting; subteam 4 ontwierp de governance.

**Beslissing**: Bouw **Concept A** (niet-lid plakt URL → live mini-kaart "wie ben je + bij wie pas je
in het netwerk" → CTA toegang) als publieke voordeur. Begrensd door een **harde globale weekcap als
pre-call gate**: vóór élke betaalde call wordt de week-spend + conservatieve voorschat gesommeerd; over
€50 = geen call. Plus per-bezoeker daglimiet, Turnstile, per-IP-vangnet, identieke-prompt-cache. Spend
per call geboekt op **echte** `response.usage` in `ai_spend_log` (léden tellen niet mee). Veilige default:
zonder Turnstile-keys staat het hele pad uit (nul spend). Fasering: fundament → Concept A → C → B.

**Alternatieven**:
- Alleen rate-limit zonder euro-cap: afgewezen — limiteert frequentie, niet euro's; één dure uitschieter leegt de pot.
- Pure IP-metering: afgewezen — achter de Cloudflare-Tunnel is `request.client.host` één upstream-IP (blind); cookie+Turnstile+weekcap is de werkende combinatie.
- Concierge-chat of Discovery als gratis voordeur: afgewezen — duurder/variabeler per call (€0,12–€1+) en zwakkere funnel.

**Gevolgen**: Kosten-uitloop is wiskundig uitgesloten (cap is een plafond vóór de call, niet een alert).
Nieuw `AiSpendLog`-model + `visitor_ai_guard`. Nieuws (`docs/vision/02`) en tool-reviews (`03`) blijven
operator-side (raken het €50-budget niet). Vereist eenmalig Turnstile-keys van Richard in Cloudflare.

---

## [2026-06-17] Visie: alle vier richtingen, datamodel holistisch

**Context**: MVP = profielen, maar "moet veel meer worden". Datamodel-keuze nu bepaalt of
uitbreiding later herbouw vereist.

**Beslissing**: Richting = directory + matchmaking + community + publieke showcase. Datamodel
nu holistisch ontworpen (member/profile/tag/offering/need/match/post/comment), bouw gefaseerd.

**Alternatieven**:
- Alleen MVP-datamodel nu, later uitbreiden: afgewezen — dwingt dure migratie/herbouw af.

**Gevolgen**: Iets meer ontwerpwerk vooraf; daarna kan elke fase additief bovenop hetzelfde model.

---

## [2026-06-17] Toegang: open registratie + admin-goedkeuring + magic-link

**Context**: Richard wil controle over wie binnenkomt, maar lage doorlopende op-last (kerneis).

**Beslissing**: Open registratieformulier → status `pending` → lichtgewicht admin-queue (één
klik goedkeuren) → daarna passwordless **magic-link** login. Goedkeuring is eenmalig per lid;
dagelijks inloggen vergt geen handwerk van Richard.

**Alternatieven**:
- Uitnodigingslink: afgewezen — zwakke identiteit, geen controle op wie binnenkomt.
- WhatsApp-OTP: afgewezen — externe SMS/WhatsApp-API, kosten per bericht, extra leverancier.
- Wachtwoorden: afgewezen — beheerlast (reset-flows, hashing-policy) zonder meerwaarde hier.

**Gevolgen**: Eénmalige handmatige goedkeuring per nieuw lid. Vereist transactionele e-mail.

---

## [2026-06-17] Zichtbaarheid: per profiel, default besloten

**Context**: "De wereld van" suggereert publiek, maar niet elk lid wil openbaar zijn.

**Beslissing**: Elk lid kiest per profiel: publiek of alleen-leden. Default = alleen-leden
(privacy-veilig). Publieke profielen krijgen openbare URL + indexeerbaar; besloten = `noindex`.

**Alternatieven**:
- Alles besloten: afgewezen — blokkeert de showcase-richting.
- Alles publiek: afgewezen — privacybezwaar, AVG-risico bij niet-instemmende leden.

**Gevolgen**: Visibility-veld vanaf Fase 1 in datamodel; directory en showcase respecteren het.

---

## [2026-06-17] Hosting: self-host M4 Docker + Cloudflare Tunnel

**Context**: Domein op Cloudflare. Kerneis: laag onderhoud, unattended. Richard draait al een
Docker-productiestack op de M4 (server-mini).

**Beslissing**: Self-host op M4 via Docker Compose, geëxposeerd met **Cloudflare Tunnel**
(`cloudflared`) — geen poortforwarding op de router. Cloudflare doet DNS, TLS en WAF.

**Alternatieven**:
- Cloudflare-native (Pages/Workers/D1): afgewezen — Richard koos expliciet self-host (controle,
  past in bestaande stack). [Was mijn initiële aanbeveling op grond van near-zero ops.]
- Vercel + Supabase: afgewezen — tweede leverancier, kosten lopen op bij groei.

**Gevolgen**: Backups/updates/monitoring liggen bij ons; sluit aan op bestaande M1-backup- en
health-routines. Cloudflare Tunnel vermijdt het grootste self-host-risico (open poorten).

---

## [2026-06-17] Stack: FastAPI + SQLAlchemy + Jinja2/htmx + Postgres

**Context**: Lage op-last, unattended, Richards sterke punt (Python/SQLAlchemy/Docker).

**Beslissing**: FastAPI + SQLAlchemy 2.x + Alembic, Postgres, server-rendered Jinja2 + htmx +
Tailwind. Geen losse SPA/JS-buildpipeline.

**Alternatieven**:
- Next.js/React-SPA: afgewezen — node-build/runtime-onderhoud, tegen lage-op-last-eis.
- Django: afgewezen — zwaarder; FastAPI+SQLAlchemy sluit beter aan op bestaande skills.

**Gevolgen**: Eén Python-service, geen frontend-build. htmx dekt matchmaking/community-interactie
incrementeel.

---

## [2026-06-17] Transactionele e-mail via Cloudflare Email Service

**Context**: Magic-link + goedkeurings-notificaties vereisen betrouwbare e-mailbezorging.
Domein staat op Cloudflare; kerneis is laagste op-last + één vendor waar mogelijk.

**Beslissing**: **Cloudflare Email Service** (public beta sinds apr 2026) via de HTTPS REST-API
(`POST /accounts/{id}/email/sending/send`), aanroepbaar vanaf de FastAPI-app op de M4 — geen
Workers-code nodig. Workers Paid-plan staat aan ($5/mnd, 3.000 mails inbegrepen). SPF/DKIM
worden automatisch op het domein gezet.

**Alternatieven**:
- Resend (€0 free tier): afgewezen — tweede vendor + tweede secret/dashboard voor marginale
  besparing; tegen de "één-vendor, lage op-last"-eis. (Adapter blijft in code als fallback.)
- Eigen SMTP-relay: afgewezen — deliverability + onderhoud zelf dragen.

**Gevolgen**: E-mail loopt via dezelfde API-token-infra als DNS + tunnel. Email-Sending-scope
op het token moet nog rond (zone werkt, sending-endpoint gaf nog 10001) + domein onboarden —
af te ronden bij het aansluiten van Fase 1. Dev gebruikt de console-outbox.

---

## [2026-06-17] Teaser live op M4 achter eigen Cloudflare Tunnel

**Context**: Community vast warm maken vóór het platform af is, zonder op de M4-deploy van de
volledige app te wachten.

**Beslissing**: Losse, minimale teaser-service (`teaser/`, FastAPI + SQLite-wachtlijst) op de
M4, geëxposeerd via een **eigen** tunnel `dewereldvan-teaser` (níét de bestaande `n8n-tunnel`),
DNS (apex + www) via de Cloudflare API. Live op https://dewereldvan.ai.

**Alternatieven**:
- Cloudflare Pages: afgewezen — token mist Pages/D1-scopes + tweede stack; tunnel hergebruikt
  de scopes die er al zijn.
- Wachten op volledige app-deploy: afgewezen — vertraagt het warmmaken nodeloos.

**Gevolgen**: Throwaway/transitioneel. Bij go-live van het platform neemt de volledige app de
tunnel-ingress over en migreren we de wachtlijst-adressen naar de `member`-tabel.

---

## [2026-06-20] Discovery: footprint-engine, gefaseerd, met confirm-poort

**Context**: leden moeten hun online werk/vermeldingen makkelijk op hun profiel krijgen. De markt
faalt op disambiguatie (naamgenoten). Engine wordt later hergebruikt door de Scout.

**Beslissing**: één `footprint_service` (zoek → entity-resolution → classificeer) met twee
consumenten (Discovery nu, Scout later). Gebouwd in fasen: **1a** = live-streamende ontdekking +
kandidaten; **1b** = crystalliseer/bevestig-laag. Hoge confidence (**≥90**, `HIGH_CONFIDENCE`)
crystalliseert auto mét undo; twijfel → 1-klik "klopt dit?"-bevestigrij. Crystalliseren is
idempotent op URL (geen duplicaten). KILL-conditie: zakt de precisie, val terug op
confirm-everything (engine blijft, auto-magie eruit).

**Alternatieven**:
- Alles altijd handmatig bevestigen: afgewezen — Richard koos auto-≥90 (PRD-default) voor de wow.
- Links dumpen zonder entity-resolution: afgewezen — disambiguatie ÍS de moat.

**Gevolgen**: false-positive-risico afgedekt door drempel + undo + idempotentie. PRD: `docs/PRD-discovery.md`.

## [2026-06-20] Discovery draait als achtergrond-job (niet inline)

**Context**: de ontdekking duurt vaak >5 min; de inline-SSE sneuvelde op de 2-min-cap
(`CHANNEL_TIMEOUT_SEC`) en bewaarde niets → terugkeren onmogelijk.

**Beslissing**: ontkoppel van het browservenster. Achtergrond-thread (`discovery_job_service`,
eigen sessie) draait de engine en persisteert naar **`DiscoveryRun`** (migr. 0019). Live-view
*tailt* de run over SSE met `Last-Event-ID`-hervatting; wie wegklikt verliest niets (terugkeer-view +
in-app chip). Webhook/2-min-cap raakt de job niet meer.

**Alternatieven**:
- Timeout ophogen: afgewezen — houdt iemand minuten op een breekbare tab.
- htmx-polling i.p.v. SSE-tail: afgewezen — SSE-tail over gepersisteerde staat hergebruikt de
  bestaande view en herstelt prima via Last-Event-ID.
- Progressive render (engine-fasering): uitgesteld — lost >5min niet op; persist maakt 't later goedkoop.

**Gevolgen**: foundation die de Scout (Fase 2) deelt. PRD: `docs/PRD-discovery.md`.

## [2026-06-20] Geen e-mail meer (behalve magic-link) → lid-gekozen notificatiekanaal

**Context**: e-mail past niet bij dit AI-native publiek; notificaties horen waar de aandacht al is.
Sluit aan op de Scout-PRD-pivot ("pull-only, geen e-mail, geen push").

**Beslissing**: e-mail blijft **alléén** voor de magic-link. Alle overige seintjes via een
**lid-gekozen kanaal**. AUGMENT, geen tweede systeem: in-app blijft de state-derived pull-chip;
een `notify()`-dispatcher voegt **push** toe naar het voorkeurskanaal. Default = in-app.
Discovery-klaar én matchmaking-intro lopen nu via `notify()` (e-mail verwijderd). Modellen
`member_channel` + `notification_pref` (migr. 0020); uitbreidbaar (nieuw kanaal = een Notifier erbij).

**Alternatieven**:
- E-mail houden voor intro's (1-op-1, tijdkritisch): afgewezen — Richard koos "álles via voorkeur-kanaal".
- Notificatie-inbox bouwen: afgewezen — de pull-chips dekken in-app al (lage op-last).

**Gevolgen**: een lid met default in-app dat de app niet opent mist realtime — Telegram is dé
push-route (bewuste trade-off). PRD: `docs/PRD-notificaties.md` · memory `dewereldvan-notificaties`.

## [2026-06-20] Telegram als eerste push-kanaal (deep-link + webhook)

**Context**: een echt push-kanaal naast in-app, met de laagste op-last.

**Beslissing**: bot **@dewereldvanaibot**. Koppelen via deep-link `t.me/<bot>?start=<token>`;
de bot-**webhook** (`POST /telegram/webhook`, secret-token-header, CSRF-exempt) koppelt de chat_id.
Eigen avatar via `setMyProfilePhoto` (Bot API 9.4). Rich content: HTML + inline-knop (robuust;
`sendRichMessage` van 10.1 bewust nog niet gebruikt). Gegate op `TELEGRAM_BOT_TOKEN` → activeert via env.

**Alternatieven**:
- Long-poll worker i.p.v. webhook: afgewezen — we hebben al een tunnel (webhook = lager op-last).

**Gevolgen**: creds in M4-`.env` (niet in git); webhook registreert zichzelf bij startup. Token
ooit roteren vóór publieke launch. Memory `dewereldvan-notificaties`.

## [2026-06-20] Discovery-verdieping: gerichte media-pass (append, media-first)

**Context**: de brede ontdekking vindt vooral eigen werk; media ÓVER een persoon
(interviews/artikelen) is een andere zoekintent. Natuurlijk agent-moment om dieper te graven.

**Beslissing**: een **focus-parameter** op de engine (`discover(..., focus="media")`) + een
opt-in-aanbod ("kom je weleens in het nieuws?"). De media-pass **append**t op de bestaande
`DiscoveryRun` (gededupeerd op URL) i.p.v. een aparte run/modus — geen schema-wijziging. Media
crystalliseert naar nieuws-`Post` (bestaand). **Media-first**; events als eigen focus uitgesteld.

**Alternatieven**:
- Aparte run per modus (`mode`-kolom + unique (member, mode)): afgewezen — append houdt schema +
  tail/resultaat/chip ongewijzigd; re-run dedupt.
- Alles in één brede pass: afgewezen — media-intent verdrinkt; opt-in spaart kosten/latency.
- Events nu meenemen: uitgesteld — eigen crystallisatie-doel (agenda) + eigen aanbod-copy.

**Gevolgen**: precisie-risico (naamgenoten in het nieuws) afgedekt door ankers + drempel + bevestigrij;
KILL de media-pass bij lage precisie (brede pass blijft). PRD: `docs/PRD-discovery-verdieping.md`.

## [2026-06-20] Affordances zijn progress-bewust (geen reeds-gebruikte verse knop)

**Context** (Richard): een ontdek-CTA bleef "Zal ik je opzoeken?" tonen ná de ontdekking, en het
media-aanbod bleef "zoek media" ook nadat die pass liep. Principe: de interface moet begrijpen wat
al gebruikt is en de vervolgstap aanpassen — geen dode/verse affordances laten staan.

**Beslissing**: stateful maken via `DiscoveryRun.passes` (voltooide focus-passes). CTA's en aanbiedingen
lezen die staat en passen zich aan (opzoeken→bekijken; "zoek media"→"al gezocht"). Dit is een **algemeen
ontwerpprincipe** voor de hele app, niet alleen Discovery: bied geen actie aan die al verbruikt is zonder
dat te tonen.

**Alternatieven**:
- Statische affordances + uitleg-tekst: afgewezen — misleidt (verse knop op verbruikte actie).
- Afleiden uit findings-types i.p.v. expliciet bijhouden: afgewezen — onbetrouwbaar (een 0-resultaat-pass
  laat geen spoor); expliciet `passes` bijhouden is eerlijk.

**Gevolgen**: nieuwe meertraps-flows houden hun voortgang bij en sturen de UI. PRD: `docs/PRD-discovery-verdieping.md`.

## [2026-11-04] De server bouwt het concept-profiel, het lid publiceert

**Context**: na de open uitnodiging (2026-11-03) haakten 5 van de 7 nieuwe leden af op de bouwpagina.
De ontdekking vond hen wel, maar duurde gemiddeld 13 minuten, en het resultaat kwam alleen op het
profiel als de browser de kaarten renderde (en zelfs dat faalde: de auto-POST stuurde geen velden mee).
Van 13 runs zijn er 2 ooit bekeken.

**Beslissing**: de achtergrond-job doet het werk zelf. Een snelle presence-ronde levert binnen een
minuut een concept (alleen lege velden, ≥85); zekere vondsten (≥90) koppelt de server. Publiceren
blijft een bewuste klik van het lid, nu bovenaan met één knop.

**Alternatieven**:
- Mail achteraf om mensen terug te halen: afgewezen, strijdig met "geen e-mail behalve de magic-link".
- Automatisch openbaar zetten: afgewezen, AVG-toestemming moet een eigen klik zijn.
- De brede ronde sneller maken: afgewezen, de diepte is juist wat de media/talks vindt; de snelle
  ronde ervoor geeft het directe resultaat.

**Gevolgen**: een concept kan fout zijn. Daarom staat het besloten, draagt het de "klopt het?"-markering
en is elk veld inline aan te passen. KILL-criterium: als leden het concept massaal aanpassen of wissen,
moet de drempel omhoog.

## [2026-11-04] Eén look zonder AI-tells, geen theme-switcher

**Context**: een nieuw lid schreef in de groep dat de site herkenbaar "Claude Code-design" is
(icoontjes, lettertypen, streepjes). Voor een community van AI-makers is een gegenereerd ogende site
een geloofwaardigheidsprobleem.

**Beslissing**: de kosmische wereld blijft, de herkenbare patronen gaan (STYLEGUIDE §8, getoetst aan
Impeccable). Eén look voor iedereen.

**Alternatieven**:
- Theme-switcher voor bezoekers (ook AI-gegenereerd): afgewezen. Bezoekers en crawlers zien toch de
  standaard, AI per bezoeker botst met "anonieme bezoekers nooit betaalde AI", en een ongecontroleerd
  thema over 100 templates is niet "tot in perfectie" te garanderen.
- Later te overwegen (eigen PRD): leden stylen hun eigen openbare profiel met AI, binnen de tokens en
  met een contrastcheck.

**Gevolgen**: nieuwe schermen volgen §8; de checklist in §6 toetst erop.

## [2026-11-04] De voordeur toont de community, niet de beheerder

**Beslissing**: de beheerder staat niet bij de uitgelichte makers op de voordeur, en de selectie roteert
per dag (foto eerst). Het nieuwsblok op de voordeur toont algemeen nieuws; artikelen óver een lid
(rol geschreven/geïnterviewd/vermeld) horen op het profiel. Bij zelf-wissen gaan die artikelen mee weg.

**Alternatieven**:
- Rotatie zonder uitsluiting: afgewezen. De voordeur van je eigen platform hoort niet over jezelf te gaan.
- Nieuws over leden alleen ontdubbelen per lid: afgewezen. Oude persberichten (vaak van jaren terug)
  zijn geen nieuws en zouden het blok blijven vullen zodra iemands footprint gekoppeld wordt.

**Gevolgen**: footprint-nieuws is profielinhoud, geen redactie-nieuws. Een nieuws-item zonder auteur
mag nooit over een persoon gaan; het wissen (`account_deletion`) bewaakt dat.

## [2026-11-08] Deploy via de gedeelde Hetzner-lib, niet via rsync van de werkmap

**Context**: de app verhuisde op 2026-11-04 naar Hetzner. De oude deploy (rsync van de werkmap naar de M4)
wees nog naar een machine waar de app niet meer draait.

**Beslissing**: `scripts/deploy.sh` op `scripts/deploy-hetzner-lib.sh` (template uit server-mini-development).
Alleen de gepushte `main` (git archive), `.env` blijft op de server, tar-backup + `pg_dump` vooraf, en pas
geslaagd als `/healthz` de nieuwe `VERSION` toont. `cloudflared` vastgepind.

**Alternatieven**:
- De oude rsync-regel omschrijven naar Hetzner: afgewezen. Die neemt ongecommit werk en lokale caches mee en
  controleert niet of de nieuwe versie live staat.

**Gevolgen**: eerst pushen, dan deployen. Een versie-upgrade van `cloudflared` is nu een bewuste wijziging in
`docker-compose.yml`.


## [2026-11-26] Gek genoeg: een losse, deelbare presentatie als voordeur

**Context**: Frank Meeuwsen stuurde een prompt door (openbaar gedeeld door Eoin McKenna) die elders een
indrukwekkende AI-presentatie opleverde. Richard wilde zien wat dewereldvan.ai daarmee kan voor een Nederlands
publiek, zonder het voorbeeld na te maken.

**Beslissing**: een eigen pagina `/gek-genoeg` op de site, niet een los artifact. Nuchtere toon met Nederlandse
ankers (tulpenmanie, ASML, Deltawerken), cijfers met bron, en de herkomst open op de pagina. Standalone template
met stijl en script inline. Het enige uit de database is het aantal openbare makers, via de gids-poort.

**Alternatieven**:
- Alleen een Claude-artifact: afgewezen. Geen eigen deelbeeld, geen eigen domein, en bezoekers komen niet bij de
  gids uit.
- Script en stijl in `/static`: afgewezen. De edge cachet statics 30 dagen en bust alleen op `cosmic.css`.

**Gevolgen**: de cijfers verouderen. METR werkt zijn pagina niet meer actief bij (laatste meetpunt april 2026);
bij een nieuwe meting passen `DATA` in het template en de datum in de colofon aan. Namen van Frank Meeuwsen en
Eoin McKenna staan op een publieke pagina: op verzoek aanpassen of weghalen.

## [2026-11-26] Gek genoeg: three.js zelf hosten voor één pagina

**Context**: de eerste versie van `/gek-genoeg` was een 2D-deeltjesveld. Naast het voorbeeld (een Three.js-stuk
met dertien 3D-scenes) schoot dat visueel tekort, terwijl het doel juist is dat mensen de pagina doorsturen.

**Beslissing**: three.js 0.170.0 als één bestand in `app/static/vendor/`, alleen geladen op `/gek-genoeg`. Geen
buildstap: de engine staat als inline ES-module in het template. Tekst, bediening en bronnen blijven HTML, zodat
de pagina leesbaar, toegankelijk en bruikbaar is zonder WebGL.

**Alternatieven**:
- three.js van een CDN: afgewezen. Een externe afhankelijkheid op een publieke pagina, en geen controle over de
  versie.
- Alle tekst in het canvas, zoals het voorbeeld: afgewezen. Dat breekt telefoonweergave, schermlezers en
  vindbaarheid.

**Gevolgen**: een nieuwe three.js-versie betekent een nieuw bestand met een nieuwe naam (statics zijn immutable
gecachet). De werelden zijn alleen op een MacBook op snelheid gemeten (120 beelden per seconde); voor trage
telefoons schakelt de resolutie automatisch terug.


## [2026-12-18] Verkeer via de gedeelde Caddy van theuws-prod, niet via de eigen tunnel

**Context**: Visitr meet bezoek uit de Caddy-toegangslogs. dewereldvan.ai liep via een eigen tunnel rechtstreeks
naar de app en kwam in geen log; verkeer en herkomst waren onbekend (dev-actie meetdekking-dewereldvan).

**Beslissing**: de hostnames naar de gedeelde tunnel van theuws-prod (`infra/scripts/cutover.py theuws-prod-01`),
door Caddy naar `dewereldvan-web:8000` op `webnet`. Hetzelfde pad als de andere sites op theuws-prod.

**Alternatieven**:
- Een eigen JSON-log in de app (middleware) die Visitr apart ophaalt: afgewezen. Tweede logformaat en tweede
  ophaalroute, terwijl de Caddy-log van theuws-prod al elke 4 uur binnenkomt.
- De eigen tunnel naar `caddy:80` laten wijzen: afgewezen. Dan moet de sidecar op `webnet` en blijft dewereldvan de
  enige site met een afwijkende tunnel.

**Gevolgen**: een siteblok in de infra-repo hoort nu bij de app. De eigen tunnel blijft voorlopig als terugweg; hij
kan weg zodra de nieuwe route een paar weken stabiel loopt.



## [2026-12-19] Proxy-headers alleen van Caddy en de eigen cloudflared

**Context**: sinds 0.128.0 hangt de app aan het gedeelde `webnet`, waar elke container van theuws-prod
`dewereldvan-web:8000` direct kan bereiken. De app geloofde `CF-Connecting-IP` en `X-Forwarded-*` van iedereen
(code-review 0.128–0.129, bevinding 4; live nagebootst).

**Beslissing**: `TrustedProxyMiddleware` (`app/proxy_trust.py`) vertrouwt die headers alleen van de hosts in
`TRUSTED_PROXIES` (standaard `caddy,cloudflared`, opgezocht via Docker-DNS, met cache en direct opnieuw opzoeken
bij een onbekend adres). Van andere hosts worden ze weggehaald.

**Alternatieven**:
- Het subnet van webnet vertrouwen: afgewezen. Daar staan juist de andere containers.
- Een geheim header-token van Caddy naar de app: afgewezen. Een geheim in het siteblok in git, en een tweede plek
  om te roteren.
- Caddy `CF-Connecting-IP` laten overschrijven: afgewezen als enige maatregel. Dat helpt niet tegen een container
  die Caddy overslaat.

**Gevolgen**: draait er ooit een andere proxy vóór de app, dan moet die in `TRUSTED_PROXIES`, anders ziet de app
het adres van die proxy (veilig: één emmer, geen spoof).

## [2026-12-31] Telpunt telt leden uit de database, zonder nieuwe opslag

**Context**: Visitr ziet het bezoek, maar niet of er iemand lid wordt.

**Beslissing**: een alleen-lezen telpunt op de ledentabel. Alleen `approved`, geen admins of testadressen. Als bron
telt alleen wat de database al weet: `uitnodiging`.

**Alternatieven**:
- Meetpunt in de browser (`ws-meet`): afgewezen. Telt ook spam en testaccounts.
- `?bron=`/`utm_source` bij het lid bewaren: niet gedaan. Dat is een nieuw gegeven per persoon en vraagt eerst een
  aangepaste privacytekst.

**Gevolgen**: aanmeldingen via het open formulier staan alleen in het totaal. Een lid dat zich wist, verdwijnt uit
eerdere tellingen.
