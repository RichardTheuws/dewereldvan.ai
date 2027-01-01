# Project Status — single source of truth

> **Onderhoudsregel**: dit bestand + `decisions.md` worden bijgewerkt **samen met
> elke `VERSION`/`CHANGELOG`-bump** (uitbreiding van Gouden Regel #1). Het is de
> "waar staan we"-waarheid; raakt het achter, dan misleidt het. Houd het kort —
> details staan in `CHANGELOG.md`, de PRD's en de memory (zie pointers onderaan).

**Laatste update**: 2027-01-01 · **Versie**: 0.130.1 · **Branch**: `main`

> **0.130.1** — `/privacy` noemt Hetzner en Telegram bij de partijen (punt 4). Live sinds 2027-01-01.
>
> **0.130.0** — Telpunt `GET /api/metrics/aanvragen` voor Visitr (aanmeldingen, alleen aantallen). Live sinds
> 2027-01-01 (met 0.130.1) en dicht (401) tot `METRICS_SECRET` in de `.env` op de server staat.
>
> **0.129.4** — Pillow, python-multipart en mcp bijgewerkt (beveiliging) en de webcontainer draait niet meer als
> root. `scripts/deploy.sh` zet het uploadvolume daarvoor op naam van `app`. Live sinds 2026-12-31.
>
> **0.129.3** — Testcontainers opruimen met `docker rm -fv`, zodat het naamloze volume niet blijft staan.
>
> **0.129.1** — Code-review opgevolgd: proxy-headers alleen van Caddy/eigen cloudflared, geen token in
> Referer, baken of Caddy-log, database op eigen naam `dewereldvan-postgres`.
>
> **0.129.0** — Meetpunt `POST /api/stap?s=geladen` op elke publieke pagina: Visitr ziet bevestigd mens.
>
> **0.128.0** — Meetdekking: dewereldvan.ai loopt via de gedeelde tunnel en Caddy van theuws-prod, zodat
> Visitr het bezoek ziet (toegangslog). Search Console-property `sc-domain:dewereldvan.ai` en een AI-scan erbij.
>
> **0.127.0** — Gek genoeg mobiel: geen tekst meer over tekst of onder de balk, liggend twee kolommen,
> vervaagde randen bij meer tekst, opgeruimde labels in de werelden, knoppen op duimmaat.
>
> **0.126.0** — Gek genoeg: de opening komt direct op stoom (zonsopkomst, lichtjes, lichtzuilen) en de knop
> "Kopieer mijn zin" bij het geboortejaar is weg.
>
> **0.125.0** — Gek genoeg: nieuwe opening (de polder slaat op hol zodra de zin af is), de eerlijke kant als
> de echte METR-metingen die na vandaag uitwaaieren, en de prompt die zichzelf uittypt en uitgroeit tot twaalf
> live miniaturen van de eerdere werelden.
>
> **0.124.0** — Gek genoeg: schermen in een nieuwe volgorde en alle teksten herschreven met overgangen; li-check
> van 63,7 naar 77,6.
>
> **0.123.1** — Fix: het deelbeeld van Gek genoeg heeft een nieuwe bestandsnaam, zodat de edge het nieuwe toont.
>
> **0.123.0** — **Gek genoeg in 3D**: `/gek-genoeg` opnieuw gebouwd met twaalf eigen 3D-werelden op een zelf
> gehoste three.js (polder, bollenveld, Veldhoven, Nederland vol lichtjes, de dijk). Tekst en bediening blijven
> HTML; METR bijgewerkt naar 20-11-2026 (ongeveer 40 uur, verdubbeling elke 3,6 maanden).

> **0.122.0** — **Gek genoeg** (`/gek-genoeg`): publieke, deelbare presentatie over de intelligentie-explosie voor
> Nederland, vijftien schermen met interactie (METR-lijn, krant vouwen, geboortejaar), bronnenpaneel en eigen
> deelbeeld. Herkomst (prompt via Eoin McKenna en Frank Meeuwsen, gemaakt door Claude) staat op de pagina.

> **0.121.1** — Fix: MCP-connector in Claude Desktop gaf "Not found 307" op `/mcp`; het kale pad antwoordt nu
> zelf (geen redirect naar `/mcp/`).
>
> **0.121.0** — Deploy bevestigt de git-revisie via `/healthz`; pre-deploy-dump met pipefail + controle, dumps
> geroteerd (10), versie uit de export.
>
> **0.120.3** — Deploy omgezet naar Hetzner: `scripts/deploy.sh` (Hetzner-lib, backup + `pg_dump` vooraf, live pas
> bij de nieuwe versie op `/healthz`), `cloudflared` vastgepind op 2026.10.7.
>
> **0.120.2** — Voordeur toont de community: beheerder niet bij de uitgelichte makers (dagelijkse rotatie), geen
> nieuws óver leden in het nieuwsblok, en zelf-wissen ruimt nieuws over het lid op.
>
> **0.120.1** — Welkomstmail bevat zelf een inloglink (72 uur, eenmalig); geen omweg via /login.
>
> **0.120.0** — **Design zonder AI-tells** (STYLEGUIDE §8): geen eyebrows, ✦/emoji, mono-labels, gloed of
> eigen gedachtestreepjes meer; één lijn-iconenset; één entree-moment per pagina.
>
> **0.119.1** — Snelle ronde gemeten op 17 s (basis-webtools + effort low; was > 4 min).
>
> **0.119.0** — **Het profiel vult zich vanzelf** (PRD `docs/PRD-profiel-vanzelf.md`): snelle presence-ronde →
> concept in lege velden (≥85) + koppelen op de server (≥90) + "Je profiel staat klaar"-kaart bovenaan. Meting:
> van de volgende 10 nieuwe leden ≥5 binnen 24 uur openbaar mét inhoud (was 1 van 7).
>
> **0.118.4** — Inloglink overleeft mail-scanners (bevestigingsknop); gids toont geen lege profielen.
>
> **0.118.3** — Open uitnodiging in de groep (2026-11-03): spamfilter laat bedrijven nu door; intro-knop niet meer over de welkom-band; mobiele nav past.
>
> **0.118.2** — Testsuite volledig groen (MCP-tests los van Playwright-loop; homepage-e2e test nu het zoeken).
>
> **0.118.1** — Fix: projecten op een profiel volgen weer `position` (relatie had geen `order_by`).
>
> **0.118.0** — **Voordeur stap 2: eerst helpen, dan werven.** Zoekveld + makers + events + nieuws boven,
> het werven ("Sta erin") onderaan. Doorklik vanaf de voordeur apart geteld (`via_home`).
>
> **0.117.0** — **Voordeur stap 1: `/zoek`** over makers, events en nieuws (nul AI, bezoekers-poort).
> PRD `docs/PRD-voordeur.md`. Volgende: de nieuwe homepage (eerst helpen, dan werven).
>
> **0.116.0** — **Nieuws: zeker (relevantie ≥85) gaat automatisch live**, twijfel blijft in `/admin/nieuws`
> (spiegelt de agenda). Wachtrij leeggemaakt: 106 nieuws + 15 events goedgekeurd, 5 verlopen events geweigerd.
>
> **0.115.1** — **Fix: MCP via dewereldvan.ai gaf "Invalid Host header"** (FastMCP stond alleen localhost toe;
> bestond al, onopgemerkt want nooit een token gebruikt). Gevonden bij de live-check van de hub-deploy.
>
> **0.115.0** — **Hub fase 1 compleet in code: maandelijkse AI-steekproef (PRD hub §4.4b).** Claude + web-search
> beantwoordt per openbaar profiel twee opdrachtgever-vragen; deterministisch gemeten of het lid genoemd wordt
> en of dewereldvan.ai als bron verschijnt. 1e van de maand, idempotent, begrensd. Migratie 0041.
> **Gedeployed 2026-10-16** (back-up vooraf, migraties 0039–0041 gedraaid), live gerookt + browser-geverifieerd.
> Volgende: persoonlijke uitnodigingsronde (§8).
>
> **0.114.0** — **Hub fase 1, stap 4a: "Je vindbaarheid" (PRD hub §4.4).** Dashboard met weergaven door
> mensen/AI-assistenten/MCP + aanvragen, wat ontbreekt, en "zo leest een AI je". Dagtellers zonder
> IP/UA/cookie (migratie 0040). Volgende: §4.4b maandelijkse AI-steekproef.
>
> **0.113.0** — **Hub fase 1, stap 3: overzichtspagina's (PRD hub §4.3).** `/gids` + zes discipline-gidsen
> met `CollectionPage`-JSON-LD, filter op "open voor", in sitemap/llms.txt; leeg/gefilterd = noindex.
> Regio wacht op een publieke opt-in. Volgende: §4.4 vindbaarheids-dashboard.
>
> **0.112.0** — **Hub fase 1, stap 2: leesbaar voor AI (PRD hub §4.2).** `/makers.json`, `/llms.txt`,
> anonieme read-only MCP (`zoek_makers`), JSON-LD `Service`/`hasOccupation`/`contactPoint`, dofollow eigen werk.
> Eén bron `directory_service` via de bezoekers-poort. Volgende: §4.3 overzichtspagina's.
>
> **0.111.0** — **Hub fase 1, stap 1: aanvragen van bezoekers (PRD hub §4.1).** Op een openbaar profiel
> kan een opdrachtgever zonder account een vraag stellen ("Werk met <naam>"); de beacons kiezen het onderwerp.
> Nul AI, Turnstile + honeypot + limieten, bezorging via Telegram/chip, inbox `/aanvragen`, 180 dagen bewaard.
> Migratie 0039. Volgt uit het hub-onderzoek (noordster bijgesteld, `docs/PRD-hub.md`). Volgende: §4.2
> AI-leesbaarheid, §4.3 overzichtspagina's, §4.4 vindbaarheids-dashboard.
>
> **0.110.0** — **Footprint-presence: eigen aanwezigheid ≠ nieuws (durende feed-fix).** De footprint-classifier
> onderscheidt nu de eigen aanwezigheid van een lid (social-profiel/bio-listing/eigen site) van dekking
> (artikel/podcast/interview) en eigen werk (project). Nieuw type **`presence`** crystalliseert NIETS — geen
> nieuws, geen Offering; auto-crystallisatie slaat 't over; de discovery-kaart toont het informatief zonder
> koppel-knop. `social` vervallen → `presence` (legacy via `is_presence`). Poort zit bij de ingestie → geen
> terugkerende handmatige curatie meer. PRD: `docs/PRD-footprint-presence.md` (optie A gebouwd; optie B = "Vind
> me online"-strip als aparte vervolg-PRD). Tests groen (1236 passed). Deploy + browser-verificatie.
>
> **0.109.0** — **Nieuws van een besloten lid volgt nu óók de profiel-zichtbaarheid (footprint-lek).** De
> live browsercheck van 0.108.0 toonde dat de attributie-byline wél geanonimiseerd was ("een lid"), maar
> footprint-nieuwsitems het lid in hun **titel** identificeren ("Frank Oonk – LinkedIn-profiel", "Wouter
> Dammers - Eve.law") + naar diens socials linken → besloten lid bleef via de feed vindbaar. Footprint is
> niet van gedeeld nieuws te onderscheiden in het schema (beide `source_kind=member`, lek-items zelfs
> `role=gedeeld`) → juiste maat = auteur-zichtbaarheid. `post_service.list_news`/`list_briefing` zijn nu
> kijker-bewust: nieuws van een niet-openbaar-zichtbare auteur valt weg voor een **bezoeker** (AI-curatie +
> profiel-loze leden blijven; een lid ziet alles). **Agenda bewust ongewijzigd** (echte meetup = publieke
> info; byline al geanonimiseerd). Tests groen (1233 passed). Deploy + live herverificatie na commit.
>
> **0.108.0** — **Member-gekoppelde content volgt nu overal de profiel-zichtbaarheid (anti-lek).** De primaire
> poort (`can_view`) stond al op elke anon-surface; de fijnmazige lagen lekten nog. Dichtgezet, alles via
> één bron (`visibility.py`): (1) **sitemap** gate't project-URLs op de `makes`-sectie (besloten `makes` →
> geen project-URLs, persoon blijft indexeerbaar); (2) **homepage-constellatie** toont de `makes_summary`-
> fallback alleen als die sectie publiek is voor de kijker; (3) **attributie op agenda/nieuws/RSVP** volgt
> `can_view` — bezoeker van een besloten/geschorst lid ziet "een lid" (geen naam/link), een ingelogd lid
> altijd de naam. Jinja-globals `can_view_profile`/`section_public`; `attendance_service` kijker-bewust.
> Tests: sitemap-sectiepoort, RSVP-attributie, render-tests /nieuws+/agenda. **Ook**: Dichtbij-setting nu
> vindbaar vanuit de AI-profielbouwer (link naast notificaties → `/profiel/bewerken#dichtbij`).
> Route-render geverifieerd (200 + verwachte elementen); volledige suite groen. **Nog live browser-verifiëren
> na deploy** (server-rendered, geen nieuwe JS).
>
> **0.103.0** — **Scene-gids live (PRD maker-podium fase 1).** `/gids/scene`: publieke, statische gids die de
> AI-pipeline (referentie → beeld → motion-transfer → hero-video) leert met kopieerbare prompt-kaarten; nudge
> `scene_gids` voor leden met werk maar zonder video; hero-studio linkt ernaar. Fase 2 (cover-stand `scene` +
> scroll-scrub) is de volgende stap uit `docs/PRD-maker-podium.md`.
>
> **0.102.4** — Video-huisstijl: `docs/VIDEO-STYLEGUIDE.md` + vaste bumpers in `assets/video/` (intro-warp /
> intro-kort / outro, opgenomen van de echte 3D-intro). Klaar om feature-demo's voor de homepage te monteren.
>
> **0.102.3** — Vervolg intro-fix: `Set-Cookie` gestript op `/static` (blokkeerde edge-caching) + CF-cache-rule
> `/static/*` (edge-TTL 30d) aangemaakt via de API. GLB komt nu van de edge i.p.v. 14–60s door de tunnel.
>
> **0.102.2** — **Fix: de 3D-wereld-act van de intro werd in productie door niemand gezien.** Twee gestapelde
> bugs (ontdekt bij het opnemen van video-studio-clips): (1) `?intro=1`/"Bekijk intro" startte vóór het
> Three.js-module-script evalueerde → altijd 2D-lite; fix = autostart op DOMContentLoaded. (2) De 1.8MB-GLB
> ging ongecachet door de tunnel (14–60s) en haalde de 2.5s-mount-gate nooit; fix = Cache-Control-middleware op
> `/static` + mount-prewarm bij de enter-gate + CF-cache-rule voor `/static/*`. Tests: `test_static_cache.py`.
>
> **0.102.1** — **PRD "Maker-podium & scene-gids" (DRAFT, wacht op goedkeuring).** Uit analyse van de virale
> "animated 3D websites"-tutorial: de look = AI-video-assets (motion-transfer) + scroll-scrub + typografie, geen
> WebGL. PRD in drie fasen: scene-gids met kopieerbare prompts + nudge `scene_guide` → cover-stand
> `beeld|film|scene` (scroll-scrub op bestaande hero-video-upload, migratie `cover_mode`) → creatieve sandboxed
> embeds (click-to-activate). Zie `docs/PRD-maker-podium.md`.
>
> **0.102.0** — **Footprint-nieuws mooier geïndexeerd + weergegeven.** Discovery-footprint-items (LinkedIn/Instagram/
> spreker-/interview-links van leden als `kind=nieuws`) misten een `source` → kale koplinks. Nu: **herkomst-chip**
> (bron of domein uit de URL via nieuwe filter `post_service.link_domain`, geen favicon/externe fetch) + **rol-correcte
> attributie die naar de graaf-knoop `/leden/{slug}` linkt** als het profiel openbaar is (besloten → naam zonder link).
> `_visible` laadt `added_by.profile` nu eager (geen N+1). Dit lost meteen de eerder gesignaleerde "footprint vervuilt
> de feed"-observatie op: niet weren, maar netjes indexeren. Tests groen (1151 passed).
>
> **0.101.1** — Fix nieuws-curatie: het model gaf soms een lege briefing (variantie). Live-diagnose bevestigde dat de
> nieuwe prompt 9 brede items oplevert (frontier-releases, open-weights, NL-beleid mét nieuw feit, NL-events), maar een
> tweede run gaf 0. Fix: bail-out-framing in de prompt verzacht + **retry-on-empty** in de job (max 1 herkansing;
> eerste run mét items retryt niet). Tests dekken beide paden.
>
> **0.101.0** — **Nieuws-curatie breder + geen broken record.** Prod-diagnose: 5/8 gecureerde items waren dezelfde
> EU AI Act-story over 3 weken; laatste run maar 2 items (allebei AI Act). Fix: (1) **twee sporen** in de prompt —
> NL/BE-beleid+leden+NL/BE-tools/events (prioriteit) én de belangrijkste wereldwijde AI-ontwikkelingen (op
> significantie); (2) **thematische spreiding** (max ~2/thema) + **no-repeat-story** (lopend verhaal alleen terug bij
> nieuw feit) + **recency** (laatste 1–2 weken); (3) streefdoel 8–12 items (`MAX_CANDIDATES` 12→15), drempel 70 blijft;
> (4) **URL-normalisatie** bij persist (`_normalize_news_url`: strip tracking-params/fragment/trailing-slash) zodat
> bijna-identieke links deduppen. Tests groen. **NB apart pad, nog te doen:** 15 discovery-footprint-links (LinkedIn/
> Instagram-profielen) staan als `kind=nieuws, source_kind=member` in de feed en vervuilen 'm — weren/herclassificeren.
>
> **0.100.5** — Fix: play-knop/mute-pill bleven zichtbaar tijdens het afspelen (`display:inline-flex` overschreef
> `[hidden]`). CSS `[hidden]`-override + optimistisch verbergen bij klik.
>
> **0.100.4** — Hero-video laadt niet meer eager (autoplay → click-to-play): cover-beeld als poster + play-knop,
> `preload="none"`; klik = gesture → laadt+speelt mét geluid. Data-zuinig; beeld-hero blijft de default.
>
> **0.100.3** — "Bekijk intro" start de intro direct (geen "Betreed de wereld"-scherm); de knopklik is zelf de
> audio-gesture. `playDirect()` in `_intro.html`, gekoppeld aan replay + `?intro=`. First-time-auto houdt de gate.
>
> **0.100.2** — Fix: "Bekijk intro" werkte niet voor ingelogde leden (de shell `concierge/_canvas.html` miste de
> intro-machinerie). `_intro.html` nu óók op het canvas (alleen op verzoek) → replay werkt overal.
>
> **0.100.1** — Hero-video: nette "voltooid"-melding na uploaden/vervangen; speelt nu één keer (geen loop meer).
> "Bekijk intro"-knop staat overal rechtsboven (nav ongated + fixed FAB op standalone pagina's) en speelt de intro
> direct af (home: replay-event; elders: `/?intro=1`).
>
> **0.100.0** — **Video in de hero**: een lid kan een mp4 als hero zetten (voorrang op het beeld). Gehost onder
> `UPLOAD_DIR` (Range-streaming via `/uploads`), veld `Profile.cover_video_url` (migr. `0035`). Gedeeld fragment
> `profiles/_cover_media.html` rendert video→beeld→nevel overal; `<video autoplay muted loop playsinline>` + poster +
> unmute-pill. Studio: mp4 uploaden/verwijderen (`…/cover/video`). Validatie = type + 64 MB-cap + MP4-magic-byte.
> PRD: `docs/PRD-hero-video.md`.
>
> **0.99.3** — Profielfoto-upload verfijnd: de bulky dashed-box weg; sterren-ring blijft centraal, eronder een
> glas-pill "✦ Wijzig foto" + kleine hint. Slepen laat de ring oplichten. Geldt op bouwen/edit/concierge.
>
> **0.99.2** — Cover-hero + hero-studio nu bovenaan de levende profielvorm (`ai/_live_form.html`), net als het
> publieke profiel → de cinematische bouwpagina (`/profiel/ai/bouwen`) krijgt eindelijk een sfeerbeeld (was kaal).
> Concierge-duplicaat verwijderd (één gedeelde `#cover`). Bediening verfraaid: glas-pills óver de hero-band i.p.v.
> kale knoppen (geldt op bouwen/edit/concierge).
>
> **0.99.1** — Hero-studio bereikbaar gemaakt vanaf `/profiel/bewerken` (stond eerst alleen op het concierge-canvas):
> nieuwe "Sfeerbeeld"-sectie na de profielfoto met de `ai/_cover.html`-kaart → "Open de hero-studio". Edit-pagina
> had al htmx+CSRF, dus de studio werkt er 1:1. CI deze sessie gerepareerd (was structureel rood, twee oorzaken).
>
> **0.99.0** — **Hero-studio**: lid krijgt echte controle over de cover (hero-beeld), binnen de kosmische stijl.
> I.p.v. één blinde re-roll nu: 3–4 **varianten** tegelijk (`generate_many`/fal `num_images`), **sfeer-chips**
> (accent/energie/motief, `CoverSteer`) + één zachte **intentie-regel** die de art-director stuurt, en
> **vastzetten** (`profile.cover_locked`, migratie `0034`) zodat de automatiek de gekozen cover met rust laat.
> Routes onder `…/cover/{studio,kaart,varianten,kies,vastzetten}`; varianten rate-limited per klik
> (`cover_service`, hergebruikt `rate_limit_ai_enrich_per_hour`), kies accepteert alleen een vertrouwde fal-URL.
> Géén rauw prompt-veld — alleen gecureerde keuzes. PRD: `docs/PRD-hero-studio.md`. Suite groen (1134 passed).
> **FAL_KEY op M4 geroteerd** (oude week af → covers stonden stil); nieuwe key gevalideerd + alleen in M4-`.env`.
>
> **0.98.1** — Terugkerende 502's opgelost: cloudflared-tunnel van QUIC → **HTTP/2** (`--protocol http2`). De
> kernel-UDP-buffer in de Docker-Desktop-VM is te klein (cloudflared-warning) → QUIC dropte periodiek alle
> tunnelverbindingen (`no recent network activity`, ~15-20s 502). HTTP/2 over TCP omzeilt dit. App was nooit
> de oorzaak (web bleef healthy). Geverifieerd: `protocol=http2`, 15/15 externe checks 200.
>
> **0.98.0** — Admin-ledenoverzicht `/admin/leden` (admin-only, noindex): álle leden ongeacht status in één
> scanbare tabel — naam/e-mail, status, rol (admin/founder), profiel-zichtbaarheid (openbaar/besloten/geen
> profiel), werk-items, **laatst-ingelogd**, lid-sinds + statustelling. Read-only naast de queue (acties blijven
> op `/admin/queue`). Lost de "ik zie Wouter wel maar Frank niet"-vraag op: geen bug, maar zichtbaarheids-setting
> (`public` vs besloten `members`). Nav-link Aanmeldingen ↔ Leden.
>
> **0.97.0** — Telegram bij élk nieuw lid (ook auto-verwelkomde). De spam-triage welkomt echte mensen automatisch
> → die slaan de admin-queue over, dus de operator zag ze nergens en kreeg geen ping (die vuurde alleen bij
> `review`). `register_submit` seint nu bij elk nieuw lid via `notify_admins` (auto-welkom = info-melding,
> twijfel = call-to-action naar de queue); idempotente herhalingen seinen niet. Tevens een weergave-audit:
> nieuwe aanmeldingen worden overal correct getoond (PASS) — publieke showcase/graaf/teller delen één poort
> (`public`+`approved`), besloten profielen surfacen voor leden via matchmaking. Observatie: 3/19 leden `public`,
> 4 zonder profiel → showcase oogt dun (privacy-default, geen weergave-bug).
>
> **0.96.3** — Lanceerdag-fix: "lid worden" gaf een 500 (`UniqueViolation` op `ix_member_email`) bij
> dubbel-submit — de idempotente bestaat-check en de INSERT waren niet atomair (TOCTOU-race). `register_member`
> draait de INSERT nu in een savepoint en handelt de race idempotent af (`created=False`, geen 500). Conftest
> kreeg het pysqlite-savepoint-recept (expliciete BEGIN + `PRAGMA foreign_keys=ON`) om dit faithfully te testen.

## Waar het draait
- **🚀 LIVE (volledige app)**: **https://dewereldvan.ai** (apex, canonical) + `www` + `app.dewereldvan.ai` —
  alle drie via de `dewereldvan-app`-tunnel naar dezelfde app. Hetzner `theuws-prod:/srv/apps/dewereldvan-app`
  (sinds 2026-11-04), Docker Compose (`web` FastAPI + `postgres` 16 + `cloudflared`). `BASE_URL=https://dewereldvan.ai`.
  Redeploy = `scripts/deploy.sh` (alleen gepushte main); migraties draaien via Dockerfile-CMD. Details: memory `dewereldvan-deploy`.
- **Teaser**: buiten dienst sinds de launch (2026-06-22, v0.79.1); stack gestopt, wachtlijst-volume bewaard.
- AI/integraties live op preview: `ANTHROPIC_API_KEY`, `FAL_KEY`, `AI_ENRICH_ENABLED=true`,
  Cloudflare Browser Rendering (screenshots), **Telegram-bot** (@dewereldvanaibot).

## Wat er staat (live op preview)
- **Toegang**: open registratie → admin-goedkeuring → passwordless magic-link → server-side sessie.
  Goedkeuren stuurt zélf de welkomst-/login-mail (v0.69.0, fail-safe in `approve_member`) — geen handmatig porren.
- **Agent-Shell**: voor ingelogde leden ís de concierge de navigatie (geen menu); interfaces
  materialiseren in-stroom via de `surface`-tool (registry in `concierge_service`). De canvas-ruststaat
  toont de levende makers-graaf (v0.68.0) en is **tijd-bewust** (v0.70.0): pas-verschenen makers gloeien +
  de kop erkent "{K} nieuw deze week" (`members_service.select_living_stars`, nul AI).
- **Profiel**: levende AI-profielbouw (`/profiel/ai/bouwen`), inline editen, fal-cover, AI-toolsets.
  **Bekijk-als-bezoeker** (`/profiel/voorbeeld`, v0.48.0): zie exact wat anderen zien vóór je publiceert —
  zelfde publieke `view.html` met `is_owner=False`, altijd `noindex`, progress-bewuste preview-chrome
  ("Maak openbaar" alleen als het nog niet openbaar is). Ingangen op bewerk-header + AI-publiceer-dok.
- **Projecten**: screenshot-hero + AI-samenvatting (Cloudflare Browser Rendering, async + nachtjob).
- **Open voor** (v0.80.0): elk profiel kan engagement-beschikbaarheid kiezen (klantwerk/trainingen/spreken/
  interviews/samenwerkingen → `Profile.open_to` JSON, `openness_service`). Publiek = gloeiende **beacons** die
  voor een bezoeker actionable zijn (klik → concierge-prefill met intro, nul AI-kosten); editor toont een
  gegronde suggestie uit de werk-items; `/leden` heeft een "Open voor"-discovery-filter.
- **Community**: agenda + nieuws (`Post`), ideeënbus, roadmap. **Agenda + nieuws zijn publiek leesbaar voor
  anon** (v0.81.0, indexeerbaar; toevoegen blijft login-gated → "Word lid"-nudge). **Bijdragen via één slimme
  input** (v0.82.0): link/tekst/voice → `post_draft_service` (Haiku, gegrond uit de link, fail-safe) maakt een
  concept → bestaande form als "controleer & plaats". De complexe forms zijn geen startpunt meer.
- **Volgt (agenda)**: categorieën + RSVP (aanwezig/organiserend/spreker) + AI-curatie die de agenda zelf vult
  met échte NL/BE-events (auto-goedkeuren wat zeker is, twijfel → queue).
- **Matchmaking**: `MatchSuggestion` + intro-flow (`Connection`) + push-chips.
- **Discovery** (footprint-engine): zoekt een lid online op → entity-resolution → classificeer →
  crystalliseer. Draait als **achtergrond-job** (`DiscoveryRun`), live-tail over SSE, terugkeer-view,
  in-app "klaar"-chip. Hoge confidence (≥90) crystalliseert auto met undo; twijfel = 1-klik bevestigrij.
  **Verdieping** (opt-in): na de brede pass biedt de agent een gerichte **media-pass** aan (`focus="media"`,
  append + dedup) die interviews/artikelen/vermeldingen óver het lid zoekt. Events = fast-follow.
  **Progress-bewust** (`DiscoveryRun.passes`, migr. 0021): de CTA + het verdiepings-aanbod passen zich aan op
  wat al liep — geen "verse" knop of reeds-gebruikt aanbod (principe: de interface begrijpt wat gebruikt is).
- **Notificaties**: **geen e-mail** (behalve magic-link) → lid-gekozen kanaal. In-app pull-chips +
  optioneel **Telegram-push** (rich: vette titel + actieknop). Instellingen op `/profiel/notificaties`
  (ook als concierge-surface). Modellen `member_channel` + `notification_pref`. **Admin-communicatie loopt
  via Telegram** (v0.73.0, `notify_admins` — directe push naar admin-Telegram, niet e-mail): nieuwe-aanmelding
  + nieuws-shortlist. Vereist dat Richard z'n Telegram koppelt.
- **MCP-server**: `/mcp` (Bearer-token per lid) — "praat met dewereldvan vanuit je eigen AI-tool".
- **Ervaring/motion** (v0.49–0.50): reveals zijn niet langer één uniform trucje. Scroll-reveal
  (`IntersectionObserver`, opt-in `data-reveal-scroll`), semantische varianten (`materialize`/`drift`)
  en per-bezoek variatie (reveal-mood + constellatie-mood). **Volledig uitgerold** (v0.50.0) over homepage,
  ledengids, projecten, agenda, nieuws, ideeën, roadmap; director htmx-bewust (geswapte fragmenten
  her-geobserveerd). Statische assets cache-gebust (`?v={{ asset_ver }}`). Volledig reduced-motion-safe.

## Huidige focus
**🔭 PIVOT (2026-06-22) — open multidisciplinair maker-platform met showcase.** Strategische koers-
wijziging: van besloten WhatsApp-groep → **open voor iedereen met AI-affiniteit, alle disciplines**.
De poort **filtert spam, niet mensen** (AI-spam-triage → auto-welkom voor echte makers, alleen twijfel
in de review-queue; nooit "niet geschikt"). Het profiel wordt een agent-gebouwde **multidisciplinaire
showcase** (project/workshop/video-showreel/audio/galerij via een typed werk-item-model = generalisatie
van `Offering`). **PRD: `docs/PRD-open-showcase.md` (v0.1.0, APPROVAL PENDING)** + beslissing 2026-06-22
in `decisions.md`. Fasering A (toegang herframen) → B (spam-triage + auto-welkom) → C (showcase) → D
(discipline-facet). **Fase A+B LIVE**: A (v0.71.0) herframede registratie/queue/mail (poort = anti-spam,
niet oordeel). B (v0.72.0): de open preview-banner + **spam-triage** (`triage_service`, Haiku) bij
registratie → **auto-welkom** voor echte makers, alleen twijfel in de queue (mét reden); nooit auto-weren;
KILL-fallback naar review bij AI-uit/fout (migr. 0026 `member.triage_note`). **Fase C increment 1 LIVE**
(v0.74.0): `Offering.kind` + `embed_html` (migr. 0027); `embed_service` maakt video/audio-showreels uit een
link (oEmbed, provider-allowlist, SSRF/XSS-veilig, fail-safe → link). **Inc.2 LIVE** (v0.75.0): workshop —
één Haiku-tool-call (`classify_work_item`) classificeert
een link als event→workshop (datum/locatie, migr. 0028), article→writing (v0.76.0), of other→project; render
past zich aan per kind. **Fase D LIVE** (v0.77.0): discipline-filter op /leden (Bouwers/Video-AI/Audio-AI/
Trainers/Publicaties) afgeleid uit `offering.kind` (geen apart datamodel) + per-kaart discipline-tags.
**Discovery-op-discipline LIVE** (v0.78.0): de match-engine is werk-soort-bewust — een `Need` die expliciet
om een workshop/video/audio/publicatie vraagt haalt werk-items van dát soort naar voren (zero-AI
`infer_desired_kinds` → `DISCIPLINE_BOOST` in de kandidaat-ranking; werk-soort meegegeven aan het LLM-oordeel).
Zo voedt de Fase-D-data nu matchmaking, niet alleen de gids-filter. **Galerij-werk-item LIVE** (v0.79.0,
Fase C inc.4 — de laatste pivot-bouwsteen): de agent herkent een portfolio-link → `kind=gallery`,
`extract_gallery_images` hotlinkt de beeld-URLs uit de Cloudflare-markdown (nul-opslag, geen SSRF), render =
beeld-raster + 🖼-badge; fail-safe < 2 beelden → blijft project. Discipline **Design** toegevoegd aan
gids-filter + match. Migratie 0029 (`offering.gallery_urls` JSON). **De pivot (A→D + showcase incrementen 1-4)
is daarmee compleet.** NB admin-comms via Telegram (v0.73.0, `notify_admins`).

### Eerdere focus (afgerond)
**Sitewide ervaring-audit + UAT-fundament** (2026-06-21, v0.56.0). Een read-only audit-workflow toetste 12
schermen tegen de noordster (W1–W5) + STYLEGUIDE: **9/10 FAIL, alleen de besloten canvas PASS** — patroon is
overal "mooi maar niet slim" (kosmische schil grotendeels conform, maar het W-mechanisme + getoonde
intelligentie/gegrondheid ontbreekt). Veel intelligentie is **al gebouwd maar wordt niet getoond/weggegooid**,
dus de meeste hoogste-leverage-ingrepen zijn "maak zichtbaar", niet "bouw". Geprioriteerd bouwplan:
- **Blok 0 (klaar, v0.56.0)** — Slimme, zelf-groeiende **UAT**: Laag 1 (route-dekkingswacht, geen-5xx +
  auth-poorten + volledigheids-gate) + Laag 2 (ervaring-invarianten: cosmic-identiteit + fonts + noindex-poort).
  Laag 3 (browser-journeys, `e2e`-marker) voorbereid; bouwen ná het homepage-kopstuk.
- **Blok 1 (klaar, v0.57.0)** — **Homepage-kopstuk** = Concept B-hybride: embedded agent-demo (W2, gedeelde
  `_home_demo.html` + `static/demo-play.js`, ook door `/demo` gebruikt), echte makers-constellatie met gegronde
  tag/tool-lijnen (W1, `compute_graph_links`), proef-chips via veilige `data-concierge-prefill`-haak (anon =
  gratis instant-matches; betaalde stream UI-geblokkeerd voor anon), prominente `/proef`-CTA. Adversarieel
  geverifieerd; 904 tests groen.
- **Anon-budget-poort (klaar, v0.57.1)** — `/concierge/stream` is leden-only voor de betaalde agent; anon krijgt
  gratis ontdek-laag + "word lid" (server-side garantie naast de UI-blokkade). Sluit de enige ongecapte betaalde
  niet-lid-route → €50/wk-cap beschermd. 905 tests groen.
- **Resterende follow-up**: Tailwind dev-CDN → vooraf-gebouwde CSS op publieke pagina's (FOUC-risico mobiel,
  pre-existing, eigen blokje).
- **Blok 2 (compleet)** — `/proef` ✅ (v0.58.0) · publiek profiel = graaf-knoop ✅ (v0.59.0) · `/leden` verbonden
  graaf ✅ (v0.60.0) · `/demo` scan→veld-causaliteit ✅ (v0.61.0). **Uitgesteld**: volledige interactieve
  force-graph op `/leden` (L-effort; eigen blok).
- **Blok 3 (compleet)** — project ✅ (v0.62.0) · nieuws ✅ (v0.62.1) · roadmap ✅ (v0.63.0) · agenda + 6
  contextuele concierge-prompts ✅ (v0.63.1) · ideeën near-duplicate-hint ✅ (v0.64.0) · auth agent-aan-de-deur
  ✅ (v0.65.0: gescripte demo op invite-landing, nul AI-kosten).
- **Hele audit-plan af** (Blok 0→3) + **Tailwind-CDN→util.css** ✅ (v0.66.0) + **dode code opgeruimd** ✅
  (v0.66.1) + **Browser-UAT (Laag 3) compleet + gedraaid + visueel geverifieerd** ✅ (v0.67.0: `tests/e2e/`,
  Playwright/Chromium tegen echte app, geseede SQLite, AI uit; 6 journeys + harde JS-error-vangst; nacht-CI-job;
  `pip install -r requirements-e2e.txt && playwright install chromium && pytest -m e2e tests/e2e/`).
- **Lid-canvas ambient graaf** ✅ (v0.68.0): de canvas landt niet meer leeg — de echte levende constellatie ("De
  wereld nu") óók voor leden, gegrond/nul-AI, browser-geverifieerd als ingelogd lid. **Inzicht**: een lid ziet
  de canvas (dual-shell), niet de publieke kopstuk-voordeur — dat moet apart verrassen.
- **Volgende (lid-canvas verras-slices)**: gegronde "sinds je weg was"-signalen (nieuwe makers deze week,
  openstaande matches/intro's via `match_service`/`connections`) in de ambient ruststaat.
- **Resterend eigen blok**: volledige interactieve `/leden`-force-graph (L-effort). **Werkregel**: nooit "af"
  zonder eigen browser-verificatie — zie memory `feedback-verify-before-done`.
- **Blok 3** — project, nieuws, agenda, ideeën, roadmap, auth.
- **Niet doen**: geen tweede look; geen LLM voor graaf-relaties (strict uit DB → nul kosten/hallucinatie); geen
  vrij betaald agent-veld op de publieke voordeur; geen nieuwe e-mailkanalen.

**Strategische richting bepaald** (2026-06-21, 4 visie-subteams → `docs/vision/`): De Wereld van AI = een
levende kaart van een open, brede AI-community waar een agent vóór het lid de graaf doorwerkt; nieuws/tools zijn
ondergeschikt aan de graaf. Goedgekeurd: **kosten-fundament → Concept A** (bezoeker bouwt live een mini-kaart
uit één URL), met groen licht voor betaalde niet-lid-calls onder een **harde €50/week-cap**.
- **Fase 1 (fundament)** live (v0.51.0): `AiSpendLog` + `visitor_ai_guard` (harde €50/wk-cap) + metering +
  Turnstile-service + `client_ip`.
- **Fase 2 = Concept A** live (v0.52.0): `/proef` — niet-lid plakt URL → gecapte Opus-call → kosmische
  mini-kaart (WIE/THEMA/MATCH) → toegang-CTA. Admin-meter op `/admin/queue`. **Geactiveerd** met Turnstile-keys
  in de M4-`.env` (2026-06-21) → het pad is nu live binnen de €50/wk-cap.

## Open taken
- [ ] **Hub fase 1 (PRD-hub, 2026-10-16)**: §4.1 aanvragen ✅ (v0.111.0) · §4.2 AI-leesbaarheid ✅
      (v0.112.0; `sameAs` wacht op de "Vind me online"-strip, regio op publieke opt-in) · §4.3 `/gids/<discipline>` ✅ (v0.113.0; regio wacht op publieke opt-in) · §4.4 dashboard ✅ (v0.114.0) + AI-steekproef ✅ (v0.115.0). **Live sinds 2026-10-16.**
      Volgende: uitnodigingsronde (§8) — let op: trainers zonder workshop-item staan in geen gids.
      Daarna: persoonlijke uitnodigingsronde (§8). Succes 2026-12-31: ≥15 openbare vermeldingen, ≥5 aanvragen.
- [ ] **Bestaande e2e-fout** (los van de hub): `test_homepage_chip_opens_concierge_prefilled` faalt ook op
      v0.110.0 (Locator.click timeout) — uitzoeken.
- [x] **Footprint-presence-pagina's uit de nieuwsfeed** (2026-07-11, data-cleanup, geen code): 7 items
      (LinkedIn/Instagram + bio-pagina's eve.law/legaldutch/heliview/cheeseinabox) mens-gecureerd verborgen
      via `post_service.set_hidden` (AuditLog, actor Richard). Echte artikelen (BNR/Omroep Veldhoven/
      frankwatching/oost.nl/businesschoice) bleven. **Bevinding**: er is GEEN betrouwbaar automatisch onderscheid
      tussen "presence/bio-pagina van het lid" en "echt artikel" — zelfde URL-vorm (`eve.law/arbiters/x` vs
      `oost.nl/nieuws/x`), en de lek-items zijn zelfs `role=gedeeld`. URL-heuristiek vangt alleen LinkedIn/Instagram.
- [x] **DURENDE FIX GEBOUWD (v0.110.0, PRD-footprint-presence optie A)**: nieuw footprint-type `presence`
      (eigen aanwezigheid: social-profiel/bio-listing/eigen site) crystalliseert NIETS — geen nieuws, geen
      Offering; auto-crystallisatie slaat 't over; discovery-kaart toont het informatief zonder koppel-knop.
      Classifier-prompt onderscheidt presence (identiteit) ⇄ media/talk/blog (dekking) ⇄ project. `social`
      vervallen → `presence` (legacy via `is_presence`). Presence-pagina's keren dus niet meer terug in de
      feed bij nieuwe discovery-runs. Tests: crystallize(presence/social) maakt niets. Deployed + browser-
      geverifieerd. **Vervolg (optioneel, aparte PRD)**: presence → "Vind me online"-strip op het profiel (§3.3B).

- [x] **Sectie-niveau zichtbaarheid (v0.106.0)**: openbaar profiel kiest per blok (bio/makes/needs/open_to)
      wat een bezoeker ziet; naam+discipline+foto = basiskaart, leden zien altijd alles. `Profile.public_sections`
      (migratie 0038), poort in `visibility.py`, anti-lek op detail/kaart/discovery-filter/JSON-LD/project-deeplink.
      Legacy `None` = volledig publiek (nul regressie). Browser-geverifieerd. PRD: `docs/PRD-zichtbaarheid-secties.md`.
- [x] **Samenkomen — datumprikker (fase 1, v0.104.0)**: `Gathering`/`GatheringDate`/`GatheringVote`/
      `GatheringInvite` (migratie 0036), `/samen`-routes + kosmische constellatie (stemmen ja/misschien/nee,
      koploper gloeit), winnende datum **klapt samen tot agenda-event** met ja-stemmers als RSVP. Auto-selectie
      via interesse-graaf (`graph_service`), één-klik-intro (geen DM). Concierge-tool `draft_gathering`.
      Browser-geverifieerd end-to-end. PRD: `docs/PRD-samenkomen.md`.
- [x] **Samenkomen — fase 2 "Dichtbij" (v0.105.0)**: opt-in grof postcode-gebied op `/profiel/dichtbij`
      (kolommen `area_*` op profile, migratie 0037; nooit exact adres), on-platform PC2→coördinaat-tabel
      (`app/geodata/pc2_centroids.json`) + haversine, afstandsband ("<25 km"/"~25–50 km") + nabij-eerst op de
      auto-selectie. Degradeert netjes. Browser-geverifieerd. `geo_service`/`location_service`.
- [ ] **Samenkomen — fase 3 (optioneel/later)**: cover_mode + scroll-scrub op de prikker; "nieuw werk deze
      week"-lint in de concierge (§3.3 PRD); concierge `draft_gathering` via een live agent-turn valideren.
- [ ] **VOLGENDE SESSIE — execution-ready plan**: agenda categorieën + RSVP (aanwezig/organiserend/spreker) +
      AI-curatie. Volledig uitgewerkt (modellen, routes, te hergebruiken patronen) in
      `.claude/plans/agenda-categorieen-rsvp-curatie.md` → direct bouwen, geen verkenning nodig. Bron-seed voor
      de auto-curatie (increment 3) nog bij Richard te bevestigen.
- [x] **Telegram end-to-end gevalideerd in prod** (2026-06-20): koppelen → discovery-job (12 findings, ~3,5 min)
      → push met knop. Koppelen is nu opt-in (voorkeur auto op telegram, v0.45.0).
- [ ] **Discovery-precisie meten**: hoeveel van de 12 findings laat een lid staan vs. afwijzen? (drempel ≥90 ijken).
- [x] **Motion-uitrol** (v0.50.0): scroll-reveal + varianten op homepage, ledengids, projecten, agenda,
      nieuws, ideeën, roadmap; director her-observeert geswapte htmx-fragmenten (geen onzichtbare content).
- [x] **Zombie-run-vangnet** (v0.49.0): `sweep_orphaned_runs` veegt bij app-start (`_lifespan`) elke verweesde
      `running`-discovery-run → `failed`. Idempotent, best-effort. Geen handmatige pre-deploy-check meer nodig.
- [x] **Concept A (Fase 2)** (v0.52.0): `/proef` live áchter `visitor_ai_guard`; admin-meter + Telegram-ping.
- [x] **Turnstile-keys gezet** (2026-06-21): widget aangemaakt, keys in M4-`.env` → Concept A geactiveerd.
- [x] **De Briefing** (nieuws, v0.53.0–0.53.1): AI-curatie (`curate_news`, wekelijks/zondag) → mens-in-de-lus
      admin-shortlist → kosmische briefing-strip. Eerste prod-run geobserveerd (3 rake kandidaten, 1 bug gevangen+gefixt); kandidaten goedgekeurd.
- [x] **Tool-reviews** (`docs/vision/03`): Fase A+B (v0.54.0, AI-dossier geen sterren, ≥1-gebruiker-drempel,
      SSRF-guard, oude-review-behoud) + Fase C (v0.55.0, mens-naast-AI-correctie-notes, admin-verberg + admin-only
      "ververs nu"). Live geverifieerd: 3 echte dossiers (Claude Code/Cursor/Obsidian). Fase D (netwerk-grounding-filter) = fast-follow.
- [ ] Browser-verificatie auto-crystallisatie-op-`load` (1b; JS, niet in TestClient te dekken).
- [x] **🚀 Launch** (2026-06-22, v0.79.1): apex+www-ingress teaser→app (CF-API), DNS omgezet, `BASE_URL`→apex,
      wachtlijst (6) → `member` (4 al lid, 2 nieuw pending), teaser gestopt. Browser-geverifieerd.
- [x] **Homepage-copy pivot-conform** (v0.79.2): hero-subkop + SEO-desc "besloten"→"open" (sluit op de banner aan).
- [ ] **Optioneel**: `www`→apex 301-redirect (nu serveren beide; canonical wijst al naar apex).

## Blokkades
- Geen harde blokkades.

## Pointers (waar staat de rest van de waarheid)
- **Recente historie + per-versie details**: `CHANGELOG.md` (canoniek, append-only).
- **Beslissingen (waarom)**: `context/decisions.md`.
- **Systeemkaart (routes, datamodel, env)**: `context/architecture.md`.
- **Per-feature PRD's**: `docs/PRD-*.md` (discovery, notificaties, scout, matchmaking, mcp, concierge, …).
- **Operationele/infra-kennis + valkuilen**: memory-dir (`MEMORY.md`-index → deploy, notificaties,
  ai-engine-constraints, toolsets, agent-shell, audit-roadmap).
