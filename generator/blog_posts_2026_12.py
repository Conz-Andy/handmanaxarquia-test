# December 2026 service articles (EN + SV). Appended to POSTS in blog_posts.py.
# Each post can carry "faqs" per language: shown under the article and output
# as FAQPage schema by render_post.

_G = "/wp-content/uploads/2026/08"
_O = "/wp-content/uploads/2024/02"
_D = "/wp-content/uploads/2026/12"

AREAS_EN = "Nerja, Torrox, Torre del Mar, Vélez-Málaga, Viñuela, Rincón de la Victoria, Benajarafe and the surrounding Axarquía"
AREAS_SV = "Nerja, Torrox, Torre del Mar, Vélez-Málaga, Viñuela, Rincón de la Victoria, Benajarafe och övriga Axarquía"

def _cta_en(extra="Send us a few photos"):
    return (f'<h2>Get a free written quote</h2>\n<p>{extra} on WhatsApp at '
            f'<a href="https://wa.me/34711027432">+34 711 027 432</a> or through our '
            f'<a href="/contact/">contact page</a>, and we will come and take a look. '
            f'Your written quote is free and valid for 30 days.</p>')

def _cta_sv(extra="Skicka några bilder"):
    return (f'<h2>Gratis skriftlig offert</h2>\n<p>{extra} via WhatsApp på '
            f'<a href="https://wa.me/34711027432">+34 711 027 432</a> eller via vår '
            f'<a href="/sv/kontakt/">kontaktsida</a>, så kommer vi och tittar. '
            f'Din skriftliga offert är gratis och gäller i 30 dagar.</p>')

NEW_POSTS = [
# ------------------------------------------------------------ render repairs
{
    "slug": "render-repairs-before-winter-axarquia",
    "slug_sv": "putsreparationer-fore-vintern-axarquia",
    "date": "2026-12-01",
    "img": (f"{_O}/axarquia-handyman-reform-garden-wall-repair-render-repaint-after.webp",
            "Garden wall in the Axarquía repaired, re-rendered and repainted by Handyman Axarquia",
            "Trädgårdsmur i Axarquía lagad, omputsad och målad av Handyman Axarquia"),
    "en": {
        "title": "Cracked render? Repair it before the winter rain",
        "meta_title": "Render Repairs in the Axarquía: Fix Cracks Before Winter",
        "desc": "Cracked or flaking render? Handyman Axarquia repairs and re-renders facades in Nerja, Torrox, Vélez-Málaga and more. Free written quote.",
        "excerpt": "A hairline crack looks harmless in summer. Once the rain comes it lets water in behind the render. Here are the signs to look for and why autumn is the time to fix it.",
        "body": f"""
<p>A hairline crack in your external render looks harmless in summer. Once the autumn and winter rains arrive, water finds its way behind it, and by spring you can have damp walls, bubbling paint and a much bigger repair to pay for.</p>

<h2>Signs your render needs attention</h2>
<ul class="tick">
<li>Cracks running across a wall, or around windows, doors and balconies</li>
<li>Patches that sound hollow when tapped</li>
<li>Flaking, powdery or crumbling surfaces</li>
<li>Damp stains or peeling paint inside, below the cracked area</li>
<li>Cracked parapets, boundary walls and terrace edges</li>
</ul>

<h2>What we do</h2>
<p>We start by finding out why the render has failed, because patching over a moving or damp wall only hides the problem. Loose and blown sections are taken back to a sound surface, the wall is repaired, and new render is applied and finished to blend with the rest of the building. For larger areas we can re-render a whole wall or facade. For the longer story of why render cracks on this coast, read <a href="/blog/rendering-vs-plastering-costa-del-sol/">why render cracks on the Costa del Sol</a>.</p>

<h2>Why autumn is the right time</h2>
<p>The dry spell before the winter rain is the best window to fix render. Repairs cure properly, and you stop water getting in before it causes <a href="/blog/damp-in-spanish-house-causes-and-fixes/">damp inside the house</a>.</p>

<h2>Where we work</h2>
<p>We carry out <a href="/plastering/">render repairs and plastering</a> across {AREAS_EN}. That includes villas, townhouses and apartment blocks, and we can price a whole building for a community of owners as well as a single home.</p>

{_cta_en()}
""",
        "faqs": [
            ("Can small cracks in render be repaired, or does it all need replacing?",
             "Small cracks and localised damage can often be repaired without redoing the whole wall. We check how widespread the problem is before recommending either."),
            ("Why does render crack?",
             "Common causes include movement in the building, age, water getting in, and poor preparation or materials the first time."),
            ("Can you work on an apartment block facade?",
             "Yes. Facade work on a block usually needs your community's approval, and we can price the whole building as well as individual owners."),
        ],
    },
    "sv": {
        "title": "Spricker putsen? Laga den före vinterregnen",
        "meta_title": "Putsreparationer i Axarquía: Laga sprickor före vintern",
        "desc": "Spricker eller flagnar fasadputsen? Handyman Axarquia lagar och putsar om fasader i Nerja, Torrox, Vélez-Málaga m.fl. Gratis skriftlig offert.",
        "excerpt": "En tunn spricka ser harmlös ut på sommaren. När regnet kommer släpper den in vatten bakom putsen. Här är tecknen att hålla utkik efter och varför hösten är rätt tid att laga.",
        "body": f"""
<p>En tunn spricka i fasadputsen ser harmlös ut på sommaren. När höst- och vinterregnen kommer tar sig vattnet in bakom putsen, och till våren kan du ha fuktiga väggar, bubblande färg och en mycket dyrare reparation.</p>

<h2>Tecken på att putsen behöver åtgärdas</h2>
<ul class="tick">
<li>Sprickor tvärs över en vägg eller runt fönster, dörrar och balkonger</li>
<li>Partier som låter ihåliga när man knackar på dem</li>
<li>Puts som flagnar, dammar eller smular sönder</li>
<li>Fuktfläckar eller flagnande färg inomhus under den spruckna ytan</li>
<li>Sprickor i parapeter, trädgårdsmurar och terrasskanter</li>
</ul>

<h2>Det här gör vi</h2>
<p>Vi börjar med att ta reda på varför putsen har släppt, eftersom en lagning över en vägg som rör sig eller är fuktig bara döljer problemet. Lösa partier knackas ned till ett fast underlag, väggen repareras och ny puts läggs på och bearbetas så att den smälter in mot resten av huset. Större ytor kan vi putsa om helt. Vill du veta mer om varför puts spricker vid kusten, läs <a href="/sv/blogg/fasadputs-costa-del-sol-varfor-den-spricker/">fasadputs på Costa del Sol och varför den spricker</a>.</p>

<h2>Varför hösten är rätt tid</h2>
<p>Den torra perioden före vinterregnen är bästa tillfället att laga puts. Lagningarna hinner härda ordentligt, och du stoppar vattnet innan det orsakar <a href="/sv/blogg/fukt-i-huset-spanien-orsaker-och-losningar/">fukt inne i huset</a>.</p>

<h2>Var vi arbetar</h2>
<p>Vi utför <a href="/sv/putsarbeten/">putsreparationer och putsarbeten</a> i {AREAS_SV}. Det gäller villor, radhus och flerbostadshus, och vi kan ge offert på en hel byggnad till samfälligheten lika väl som till en enskild ägare.</p>

{_cta_sv()}
""",
        "faqs": [
            ("Kan små sprickor lagas, eller måste allt göras om?",
             "Små sprickor och lokala skador kan ofta lagas utan att hela väggen görs om. Vi bedömer hur omfattande skadan är innan vi rekommenderar något."),
            ("Varför spricker puts?",
             "Vanliga orsaker är rörelser i byggnaden, ålder, vatten som tränger in och dåligt förarbete eller fel material från början."),
            ("Kan ni arbeta på fasaden till ett flerbostadshus?",
             "Ja. Fasadarbeten kräver oftast samfällighetens godkännande, och vi kan ge offert på hela byggnaden såväl som till enskilda ägare."),
        ],
    },
},
# --------------------------------------------------------- plastering
{
    "slug": "plastering-skimming-gotele-removal-axarquia",
    "slug_sv": "putsning-spackling-ta-bort-gotele-axarquia",
    "date": "2026-12-01",
    "img": (f"{_G}/handyman-axarquia-livingroom-logburner-after.webp",
            "Living room in the Axarquía with smooth plastered walls after a Handyman Axarquia reform",
            "Vardagsrum i Axarquía med släta putsade väggar efter en renovering av Handyman Axarquia"),
    "en": {
        "title": "Plastering and skimming: smooth walls ready for paint",
        "meta_title": "Plastering and Skimming in the Axarquía | Handyman Axarquia",
        "desc": "Interior plastering, skimming, gotelé removal and Venetian plaster across Nerja, Torrox and Vélez-Málaga. Free written quote.",
        "excerpt": "Uneven, cracked or textured walls show through even the best paint. Here is how we plaster, skim and remove gotelé, one room at a time.",
        "body": f"""
<p>Good plastering is the foundation of a good paint finish. Uneven, cracked or textured walls show through even the best paint, so getting the surface right first makes everything after it look better.</p>

<h2>What we offer</h2>
<ul class="tick">
<li><strong><a href="/plastering/">Plastering</a></strong> of new and repaired walls and ceilings</li>
<li><strong>Skimming</strong> over old or uneven surfaces for a smooth, flat finish</li>
<li><strong>Gotelé removal</strong>, taking dated textured walls back to smooth</li>
<li><strong>Crack and damage repairs</strong> before repainting</li>
<li><strong>Venetian plaster</strong> for a polished decorative finish</li>
</ul>

<h2>Living in the house while we work</h2>
<p>We can plaster one room at a time, so you can carry on using the rest of your home. We keep the work area tidy and protect floors and furniture.</p>

<h2>Between guests</h2>
<p>For holiday and rental owners, we can skim and repaint a whole apartment between bookings, so it is ready for the next guests.</p>

<h2>Gotelé: is it worth removing?</h2>
<p>Textured gotelé walls are hard to repaint and collect dust. Skimming them smooth gives a cleaner, more modern look and makes future repainting far easier.</p>

<h2>Where we work</h2>
<p>{AREAS_EN}.</p>

{_cta_en("Message us")}
""",
        "faqs": [
            ("What is the difference between plastering and skimming?",
             "Plastering builds up or repairs a wall surface, while skimming adds a thin smooth layer over an existing surface to give a flat finish ready for paint."),
            ("Can you remove gotelé?",
             "Yes. We can skim over textured gotelé walls to leave a smooth, modern finish."),
            ("Do I have to move out while you plaster?",
             "No. We can work one room at a time so you can keep using the rest of your home."),
        ],
    },
    "sv": {
        "title": "Putsning och spackling: släta väggar redo för färg",
        "meta_title": "Putsning och spackling i Axarquía | Handyman Axarquia",
        "desc": "Invändig putsning, spackling, borttagning av gotelé och venetiansk puts i Nerja, Torrox och Vélez-Málaga. Gratis skriftlig offert.",
        "excerpt": "Ojämna, spruckna eller strukturerade väggar syns igenom även den bästa färgen. Så här putsar, spacklar och tar vi bort gotelé, ett rum i taget.",
        "body": f"""
<p>Bra putsning är grunden för ett bra målningsresultat. Ojämna, spruckna eller strukturerade väggar syns igenom även den bästa färgen, så när underlaget blir rätt från början blir allt som kommer efter bättre.</p>

<h2>Det här erbjuder vi</h2>
<ul class="tick">
<li><strong><a href="/sv/putsarbeten/">Putsning</a></strong> av nya och lagade väggar och tak</li>
<li><strong>Spackling</strong> av gamla eller ojämna ytor till en slät, plan yta</li>
<li><strong>Borttagning av gotelé</strong>, så att daterade strukturväggar blir släta igen</li>
<li><strong>Lagning av sprickor och skador</strong> före målning</li>
<li><strong>Venetiansk puts</strong> för en polerad dekorativ yta</li>
</ul>

<h2>Du kan bo kvar medan vi arbetar</h2>
<p>Vi kan ta ett rum i taget så att du kan använda resten av hemmet. Vi håller arbetsplatsen städad och skyddar golv och möbler.</p>

<h2>Mellan gästerna</h2>
<p>För ägare av semester- och uthyrningsbostäder kan vi spackla och måla om en hel lägenhet mellan bokningarna, så att den är redo för nästa gäster.</p>

<h2>Gotelé: är det värt att ta bort?</h2>
<p>Strukturväggar med gotelé är svåra att måla om och samlar damm. Spacklar man dem släta blir intrycket renare och modernare, och det blir mycket enklare att måla om i framtiden.</p>

<h2>Var vi arbetar</h2>
<p>{AREAS_SV}.</p>

{_cta_sv("Skriv till oss")}
""",
        "faqs": [
            ("Vad är skillnaden mellan putsning och spackling?",
             "Putsning bygger upp eller lagar en väggyta, medan spackling lägger ett tunt slätt skikt över en befintlig yta så att den blir plan och redo för färg."),
            ("Kan ni ta bort gotelé?",
             "Ja. Vi kan spackla över strukturväggar med gotelé och lämna en slät, modern yta."),
            ("Måste jag flytta ut medan ni putsar?",
             "Nej. Vi kan arbeta ett rum i taget så att du kan använda resten av hemmet."),
        ],
    },
},
# ------------------------------------------------- holiday home maintenance
{
    "slug": "holiday-rental-home-maintenance-axarquia",
    "slug_sv": "underhall-semesterbostad-uthyrning-axarquia",
    "date": "2026-12-01",
    "img": (f"{_G}/handyman-axarquia-terrace-planters-after.webp",
            "Holiday home roof terrace in the Axarquía refreshed by Handyman Axarquia",
            "Takterrass på en semesterbostad i Axarquía, uppfräschad av Handyman Axarquia"),
    "en": {
        "title": "Looking after your holiday or rental home on the Costa del Sol",
        "meta_title": "Holiday Home Maintenance in the Axarquía | Handyman Axarquia",
        "desc": "Reliable repairs, painting and turnaround work for holiday and rental homes in Nerja, Torrox and Torre del Mar. Free written quote.",
        "excerpt": "If you own a holiday let in the Axarquía you probably don't live next door. Here is how a reliable local team keeps it in shape between guests and seasons.",
        "body": f"""
<p>If you own a holiday or rental property in the Axarquía, you probably do not live next door. A reliable local team who can fix problems quickly keeps your guests happy and your reviews strong.</p>

<h2>Jobs we handle</h2>
<ul class="tick">
<li>General repairs and odd jobs</li>
<li>Painting and touch-ups between bookings</li>
<li><a href="/plastering/">Plastering, render repairs</a> and damp treatment</li>
<li><a href="/tiling/">Tiling</a>, kitchen and bathroom fixes</li>
<li>Terrace, parapet and boundary wall repairs</li>
</ul>

<h2>Quick turnaround</h2>
<p>Between guests, time is tight. We plan the work so your property is back in order for the next arrival, and we leave it clean and tidy.</p>

<h2>Before and after the season</h2>
<p>The quiet months are the best time for bigger jobs. A pre-season check and repair round catches small problems before they become complaints (see our <a href="/blog/holiday-rental-pre-season-checklist-axarquia/">pre-season checklist</a>), and a post-season visit deals with the wear and tear of a busy summer.</p>

<h2>Working while you are away</h2>
<p>We can arrange access with you or your property manager and send photos when the work is done, so you can see the result without being there.</p>

<h2>Where we work</h2>
<p>{AREAS_EN}.</p>

{_cta_en("Send us a few details or photos")}
""",
        "faqs": [
            ("Can you work while I am abroad?",
             "Yes. We can arrange access with you or your property manager and send photos when the job is finished."),
            ("Can you fit work in between guest bookings?",
             "We plan the work around your calendar so the property is ready for the next arrival."),
            ("Which jobs are best done in the quiet months?",
             "Bigger jobs such as render repairs, plastering and repainting suit the quiet months, before the season starts."),
        ],
    },
    "sv": {
        "title": "Så tar du hand om din semester- eller uthyrningsbostad på Costa del Sol",
        "meta_title": "Underhåll av semesterbostad i Axarquía | Handyman Axarquia",
        "desc": "Pålitliga reparationer, målning och iordningställande för semester- och hyresbostäder i Nerja, Torrox och Torre del Mar. Gratis skriftlig offert.",
        "excerpt": "Äger du en semesterbostad i Axarquía bor du troligen inte intill. Så håller ett pålitligt lokalt team den i skick mellan gäster och säsonger.",
        "body": f"""
<p>Äger du en semester- eller uthyrningsbostad i Axarquía bor du troligen inte intill. Ett pålitligt lokalt team som snabbt kan åtgärda problem gör att gästerna blir nöjda och omdömena förblir bra.</p>

<h2>Jobb vi tar hand om</h2>
<ul class="tick">
<li>Allmänna reparationer och småjobb</li>
<li>Målning och bättringar mellan bokningarna</li>
<li><a href="/sv/putsarbeten/">Putsning, putsreparationer</a> och fuktåtgärder</li>
<li><a href="/sv/kakel/">Kakel och klinker</a> samt köks- och badrumsfixar</li>
<li>Reparation av terrasser, parapeter och murar</li>
</ul>

<h2>Snabbt iordningställande</h2>
<p>Mellan gästerna är tiden knapp. Vi planerar arbetet så att bostaden är i ordning till nästa ankomst, och vi lämnar den ren och städad.</p>

<h2>Före och efter säsongen</h2>
<p>De lugna månaderna är bäst för större jobb. En genomgång med reparationer före säsongen fångar små problem innan de blir klagomål (se vår <a href="/sv/blogg/forbereda-uthyrningsbostad-sasong-spanien/">checklista inför säsongen</a>), och ett besök efter säsongen tar hand om slitaget efter en intensiv sommar.</p>

<h2>När du är bortrest</h2>
<p>Vi kan ordna tillträde med dig eller din förvaltare och skicka bilder när jobbet är klart, så att du ser resultatet utan att behöva vara på plats.</p>

<h2>Var vi arbetar</h2>
<p>{AREAS_SV}.</p>

{_cta_sv("Skicka några detaljer eller bilder")}
""",
        "faqs": [
            ("Kan ni arbeta medan jag är utomlands?",
             "Ja. Vi kan ordna tillträde med dig eller din förvaltare och skicka bilder när jobbet är klart."),
            ("Kan ni passa in arbetet mellan gästbokningar?",
             "Vi planerar arbetet efter din kalender så att bostaden är redo för nästa ankomst."),
            ("Vilka jobb passar bäst under lågsäsongen?",
             "Större jobb som putsreparationer, putsning och ommålning passar de lugna månaderna, innan säsongen börjar."),
        ],
    },
},
# ------------------------------------------------------------ epoxy floors
{
    "slug": "epoxy-resin-floors-malaga-axarquia",
    "slug_sv": "epoxigolv-malaga-axarquia",
    "date": "2026-12-01",
    "img": (f"{_D}/handyman-axarquia-epoxy-resin-floor.webp",
            "Handyman Axarquia epoxy resin floors: seamless floors for garages, kitchens and workshops",
            "Handyman Axarquia epoxigolv: fogfria golv för garage, kök och verkstäder"),
    "en": {
        "title": "Epoxy resin floors: seamless, tough and easy to clean",
        "meta_title": "Epoxy Resin Floors in Málaga: Seamless and Hard-Wearing",
        "desc": "Seamless epoxy resin floors for garages, kitchens, utility rooms and workshops in the Axarquía. Easy to clean and built to last. Free quote.",
        "excerpt": "One continuous surface with no grout lines, hard-wearing and easy to clean. Where epoxy floors work, where they don't, and why preparation matters.",
        "body": f"""
<p>An epoxy resin floor gives you one continuous surface with no tile joints or grout lines. It is hard-wearing, simple to keep clean and available in a range of colours and finishes.</p>

<h2>Where epoxy floors work well</h2>
<ul class="tick">
<li><strong>Garages</strong>, where it stands up to car traffic, oil and dirt</li>
<li><strong>Workshops and storerooms</strong>, where a tough, wipe-clean surface matters</li>
<li><strong>Kitchens and utility rooms</strong>, where spills and hygiene are a daily concern</li>
<li><strong>Indoor commercial spaces</strong> that need a durable, easy-care floor</li>
</ul>

<h2>Why choose epoxy</h2>
<ul class="tick">
<li><strong>Seamless:</strong> no joints for dirt and moisture to collect in</li>
<li><strong>Durable:</strong> resists wear, scuffs and everyday knocks</li>
<li><strong>Easy to clean:</strong> a mop is usually all it needs</li>
<li><strong>Smart finish:</strong> a clean, modern look in your choice of colour</li>
</ul>

<h2>Preparation matters</h2>
<p>The life of a resin floor depends on the surface underneath. The base needs to be sound, clean and dry before any resin goes down, and cracks or damaged areas have to be repaired first. A well-prepared floor will last far longer than a rushed one.</p>

<h2>A note on outdoor areas</h2>
<p>Epoxy is best suited to indoor and covered spaces, because strong sun can discolour it. For terraces, patios and driveways in full sun, ask us about <a href="/blog/decorative-printed-concrete-patios-axarquia/">decorative printed concrete</a> instead, or see our guide to the <a href="/blog/best-tiles-andalusian-climate/">best tiles for the Andalusian climate</a>.</p>

<h2>Where we work</h2>
<p>{AREAS_EN}.</p>

{_cta_en("Send us the room size and a few photos")}
""",
        "faqs": [
            ("Is epoxy suitable for outdoor terraces?",
             "Epoxy is best for indoor and covered areas. For sunny outdoor spaces, printed concrete is usually a better choice."),
            ("Is an epoxy floor easy to keep clean?",
             "Yes. With no joints, it can usually be kept clean with a mop and an everyday cleaner."),
            ("Does the floor need preparing first?",
             "Yes. The base must be sound, clean and dry, and any cracks repaired, before resin is applied."),
        ],
    },
    "sv": {
        "title": "Epoxigolv: fogfritt, tåligt och lätt att hålla rent",
        "meta_title": "Epoxigolv i Málaga: Fogfritt och slitstarkt golv",
        "desc": "Fogfria epoxigolv för garage, kök, tvättstugor och verkstäder i Axarquía. Lätta att rengöra och byggda för att hålla. Gratis offert.",
        "excerpt": "En sammanhängande yta utan fogar, slitstark och lätt att rengöra. Var epoxigolv passar, var de inte passar och varför förarbetet är avgörande.",
        "body": f"""
<p>Ett epoxigolv ger dig en enda sammanhängande yta utan fogar mellan plattor. Det är slitstarkt, lätt att hålla rent och finns i många färger och utföranden.</p>

<h2>Där epoxigolv passar bra</h2>
<ul class="tick">
<li><strong>Garage</strong>, där det tål bilar, olja och smuts</li>
<li><strong>Verkstäder och förråd</strong>, där en tålig yta som går att torka av är viktig</li>
<li><strong>Kök och tvättstugor</strong>, där spill och hygien är vardag</li>
<li><strong>Lokaler inomhus</strong> som behöver ett hållbart och lättskött golv</li>
</ul>

<h2>Varför välja epoxi</h2>
<ul class="tick">
<li><strong>Fogfritt:</strong> inga fogar där smuts och fukt kan samlas</li>
<li><strong>Hållbart:</strong> tål slitage, repor och vardagliga stötar</li>
<li><strong>Lätt att rengöra:</strong> oftast räcker en mopp</li>
<li><strong>Snyggt:</strong> ett rent, modernt intryck i valfri färg</li>
</ul>

<h2>Förarbetet är avgörande</h2>
<p>Ett epoxigolvs livslängd beror på underlaget. Det måste vara fast, rent och torrt innan epoxin läggs, och sprickor eller skadade partier måste lagas först. Ett väl förberett golv håller mycket längre än ett som gjorts i all hast.</p>

<h2>Utomhus</h2>
<p>Epoxi passar bäst inomhus och under tak, eftersom stark sol kan missfärga det. För terrasser, uteplatser och uppfarter i full sol, fråga oss om <a href="/sv/blogg/praglad-betong-uteplats-axarquia/">dekorativ präglad betong</a> i stället, eller läs vår guide om <a href="/sv/blogg/plattor-terrass-pool-andalusien/">plattor för terrass och pool i Andalusien</a>.</p>

<h2>Var vi arbetar</h2>
<p>{AREAS_SV}.</p>

{_cta_sv("Skicka rummets storlek och några bilder")}
""",
        "faqs": [
            ("Passar epoxi på en terrass utomhus?",
             "Epoxi passar bäst inomhus och under tak. För soliga ytor utomhus är präglad betong oftast ett bättre val."),
            ("Är ett epoxigolv lätt att hålla rent?",
             "Ja. Utan fogar räcker det oftast med mopp och vanligt rengöringsmedel."),
            ("Måste golvet förberedas?",
             "Ja. Underlaget måste vara fast, rent och torrt, och eventuella sprickor lagade, innan epoxin läggs."),
        ],
    },
},
# ------------------------------------------------------------ kitchen reforms
{
    "slug": "kitchen-reforms-axarquia-one-team",
    "slug_sv": "koksrenovering-axarquia-ett-team",
    "date": "2026-12-01",
    "img": (f"{_G}/handyman-axarquia-kitchen-reform-arch-after.webp",
            "Kitchen reform in the Axarquía with new tiling and finished walls by Handyman Axarquia",
            "Köksrenovering i Axarquía med nytt kakel och färdiga väggar av Handyman Axarquia"),
    "en": {
        "title": "Kitchen reforms in the Axarquía: one team from start to finish",
        "meta_title": "Kitchen Reforms in the Axarquía: Tiling, Plastering, Painting",
        "desc": "Planning a kitchen reform? One team handles tiling, plastering, painting and finishing in Nerja, Torre del Mar and Vélez-Málaga. Free written quote.",
        "excerpt": "Coordinating several trades is often the hardest part of a kitchen reform. Here is what one team can take care of, and how the job runs.",
        "body": f"""
<p>A kitchen reform involves several trades, and coordinating them is often the hardest part. Using one team for the building work means fewer delays, fewer messages to keep track of and a more consistent finish.</p>

<h2>What a kitchen reform can include</h2>
<ul class="tick">
<li>Removing old tiles and taking walls back to a sound surface</li>
<li><a href="/plastering/">Plastering</a> and skimming walls and ceilings</li>
<li>Wall and floor <a href="/tiling/">tiling</a></li>
<li>Painting and decorating</li>
<li>Repairs to walls and surfaces before the new kitchen goes in</li>
</ul>

<h2>How we work</h2>
<ol>
<li><strong>Visit and quote:</strong> we come and look at the space, and you receive a free written quote.</li>
<li><strong>Plan:</strong> we agree the work and timing with you.</li>
<li><strong>Build:</strong> the work is done in a sensible order, with the area kept as tidy as possible.</li>
<li><strong>Finish:</strong> final touches, a clean-up and a walk-round with you.</li>
</ol>

<h2>Why it pays to get the walls right</h2>
<p>New units, tiles and worktops only look as good as the walls behind them. Taking the time to repair and prepare the surfaces first gives a finish that lasts. If you are used to kitchens in the UK or Sweden, our article on <a href="/blog/kitchen-renovation-spain-uk-sweden-differences/">how kitchen renovations differ in Spain</a> is worth a read too, and you can see more on our <a href="/kitchens/">kitchens page</a>.</p>

<h2>Rental and holiday kitchens</h2>
<p>A refreshed kitchen is one of the best ways to lift a holiday let. We can plan the work around your bookings.</p>

<h2>Where we work</h2>
<p>{AREAS_EN}.</p>

{_cta_en("Tell us about your kitchen")}
""",
        "faqs": [
            ("Can one team handle the building side of a kitchen reform?",
             "Yes. We handle the plastering, tiling, painting and finishing so you deal with one person."),
            ("Do I get a quote before work starts?",
             "Yes. We come and look at the space and give you a free written quote, valid for 30 days."),
            ("Can you plan work around holiday lets?",
             "Yes. We can plan the work around your bookings."),
        ],
    },
    "sv": {
        "title": "Köksrenovering i Axarquía: ett team från start till mål",
        "meta_title": "Köksrenovering i Axarquía: Kakel, puts och målning",
        "desc": "Planerar du en köksrenovering? Ett team sköter kakel, puts, målning och slutfinish i Nerja, Torre del Mar och Vélez-Málaga. Gratis skriftlig offert.",
        "excerpt": "Att samordna flera hantverkare är ofta det svåraste med en köksrenovering. Här är vad ett team kan ta hand om och hur jobbet går till.",
        "body": f"""
<p>En köksrenovering kräver flera yrkesgrupper, och att samordna dem är ofta det svåraste. Med ett och samma team för byggarbetet blir det färre förseningar, färre meddelanden att hålla reda på och ett jämnare resultat.</p>

<h2>Det här kan en köksrenovering omfatta</h2>
<ul class="tick">
<li>Rivning av gammalt kakel och förarbete av väggarna till ett fast underlag</li>
<li><a href="/sv/putsarbeten/">Putsning</a> och spackling av väggar och tak</li>
<li><a href="/sv/kakel/">Kakel och klinker</a> på vägg och golv</li>
<li>Målning och tapetsering</li>
<li>Lagning av väggar och ytor innan det nya köket monteras</li>
</ul>

<h2>Så går det till</h2>
<ol>
<li><strong>Besök och offert:</strong> vi tittar på utrymmet och du får en gratis skriftlig offert.</li>
<li><strong>Planering:</strong> vi kommer överens med dig om arbetet och tidsplanen.</li>
<li><strong>Utförande:</strong> arbetet görs i rätt ordning och vi håller det så städat som möjligt.</li>
<li><strong>Slutfinish:</strong> sista detaljerna, städning och en genomgång tillsammans med dig.</li>
</ol>

<h2>Därför lönar det sig att få väggarna rätt</h2>
<p>Nya skåp, kakel och bänkskivor blir bara så snygga som väggarna bakom dem. Tar man sig tid att laga och förbereda ytorna först får man ett resultat som håller. Är du van vid kök i Sverige är vår artikel om <a href="/sv/blogg/koksrenovering-spanien-skillnader/">skillnaderna vid köksrenovering i Spanien</a> också värd att läsa, och mer finns på vår <a href="/sv/kok/">köksida</a>.</p>

<h2>Kök i uthyrningsbostäder</h2>
<p>Ett uppfräschat kök är ett av de bästa sätten att lyfta en semesterbostad. Vi kan planera arbetet efter dina bokningar.</p>

<h2>Var vi arbetar</h2>
<p>{AREAS_SV}.</p>

{_cta_sv("Berätta om ditt kök")}
""",
        "faqs": [
            ("Kan ett team sköta hela byggdelen av en köksrenovering?",
             "Ja. Vi sköter putsning, kakel, målning och slutfinish så att du bara har en kontakt."),
            ("Får jag en offert innan arbetet börjar?",
             "Ja. Vi tittar på utrymmet och ger dig en gratis skriftlig offert som gäller i 30 dagar."),
            ("Kan ni planera arbetet efter uthyrningen?",
             "Ja. Vi kan planera arbetet efter dina bokningar."),
        ],
    },
},
# ------------------------------------------------------ printed concrete
{
    "slug": "decorative-printed-concrete-patios-axarquia",
    "slug_sv": "praglad-betong-uteplats-axarquia",
    "date": "2026-12-01",
    "img": (f"{_G}/handyman-axarquia-pergola-vinuela-after.webp",
            "Printed-concrete driveway and new pergola on a property near Viñuela by Handyman Axarquia",
            "Uppfart i präglad betong och ny pergola på en fastighet nära Viñuela, utförd av Handyman Axarquia"),
    "en": {
        "title": "Decorative printed concrete: patios and paths that last",
        "meta_title": "Decorative Printed Concrete for Patios and Driveways in Málaga",
        "desc": "Printed concrete patios, terraces, paths and pool surrounds across the Axarquía. Slip-resistant and low maintenance. Free written quote.",
        "excerpt": "The look of stone, slate or brick with the strength of concrete. Where printed concrete works, why it suits the Axarquía, and how to make it last.",
        "body": f"""
<p>Printed (or stamped) concrete gives you the look of stone, slate or brick with the strength of concrete. It is a popular choice for outdoor areas in the Axarquía because it handles sun, rain and heavy use.</p>

<h2>Where it works well</h2>
<ul class="tick">
<li><strong>Patios and terraces</strong></li>
<li><strong>Driveways and paths</strong></li>
<li><strong>Pool surrounds</strong>, with a slip-resistant finish</li>
<li><strong>Garden steps and entrances</strong></li>
</ul>

<h2>Why choose printed concrete</h2>
<ul class="tick">
<li><strong>Choice of patterns and colours</strong> to suit your house and garden</li>
<li><strong>Tough and long-lasting</strong> compared with loose paving</li>
<li><strong>Slip-resistant</strong> when finished correctly, which suits pool areas</li>
<li><strong>Low maintenance:</strong> no gaps for weeds, and easy to sweep and wash</li>
</ul>

<h2>Getting a lasting result</h2>
<p>A good printed concrete surface starts with proper groundwork and a well-prepared base. Sealing the finished surface protects the colour and makes it easier to clean, and resealing every few years keeps it looking fresh. Bigger outdoor projects can need a licence, so see our guide to <a href="/blog/building-licence-spain-obra-menor-obra-mayor/">building licences in Spain</a>.</p>

<h2>Indoor floors</h2>
<p>For garages, kitchens and utility rooms, take a look at <a href="/blog/epoxy-resin-floors-malaga-axarquia/">epoxy resin floors</a>.</p>

<h2>Where we work</h2>
<p>{AREAS_EN}.</p>

{_cta_en("Send us the area size and a few photos")}
""",
        "faqs": [
            ("Is printed concrete slip-resistant?",
             "It can be, when finished correctly, which is why it suits pool surrounds."),
            ("Does it need maintenance?",
             "Very little. Sealing protects the colour, and resealing every few years keeps it looking fresh."),
            ("Can I choose the pattern and colour?",
             "Yes. Printed concrete comes in a range of patterns and colours to suit your property."),
        ],
    },
    "sv": {
        "title": "Dekorativ präglad betong: uteplatser och gångar som håller",
        "meta_title": "Präglad betong för uteplats och uppfart i Málaga",
        "desc": "Präglad betong till uteplatser, terrasser, gångar och poolområden i Axarquía. Halksäker och lättskött. Gratis skriftlig offert.",
        "excerpt": "Utseendet av sten, skiffer eller tegel med betongens styrka. Var präglad betong passar, varför den fungerar i Axarquía och hur den håller länge.",
        "body": f"""
<p>Präglad (eller stämplad) betong ger utseendet av sten, skiffer eller tegel med betongens styrka. Den är populär för ytor utomhus i Axarquía eftersom den tål sol, regn och hårt slitage.</p>

<h2>Där den passar bra</h2>
<ul class="tick">
<li><strong>Uteplatser och terrasser</strong></li>
<li><strong>Uppfarter och gångar</strong></li>
<li><strong>Runt poolen</strong>, med halksäker yta</li>
<li><strong>Trappor i trädgården och entréer</strong></li>
</ul>

<h2>Varför välja präglad betong</h2>
<ul class="tick">
<li><strong>Många mönster och färger</strong> som passar ditt hus och din trädgård</li>
<li><strong>Tålig och långlivad</strong> jämfört med lösa plattor</li>
<li><strong>Halksäker</strong> när den utförs rätt, vilket passar runt poolen</li>
<li><strong>Lättskött:</strong> inga fogar där ogräs växer, och lätt att sopa och spola</li>
</ul>

<h2>För ett hållbart resultat</h2>
<p>En bra yta i präglad betong börjar med ordentligt markarbete och ett väl förberett underlag. En försegling skyddar färgen och gör ytan lättare att rengöra, och ny försegling med några års mellanrum håller den fräsch. Större projekt utomhus kan kräva tillstånd, se vår guide om <a href="/sv/blogg/bygglov-spanien-obra-menor-obra-mayor/">bygglov i Spanien</a>.</p>

<h2>Golv inomhus</h2>
<p>För garage, kök och tvättstugor, titta på <a href="/sv/blogg/epoxigolv-malaga-axarquia/">epoxigolv</a>.</p>

<h2>Var vi arbetar</h2>
<p>{AREAS_SV}.</p>

{_cta_sv("Skicka ytans storlek och några bilder")}
""",
        "faqs": [
            ("Är präglad betong halksäker?",
             "Den kan vara det när den utförs rätt, och därför passar den runt pooler."),
            ("Behöver den underhåll?",
             "Mycket lite. Försegling skyddar färgen, och ny försegling med några års mellanrum håller den fräsch."),
            ("Kan jag välja mönster och färg?",
             "Ja. Präglad betong finns i många mönster och färger som passar din fastighet."),
        ],
    },
},
]
