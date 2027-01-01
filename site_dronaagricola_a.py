# Artículos y correcciones del 26 nov 2026 (build.py los carga si existe este archivo).
# Corrección importante: la aplicación de fitosanitarios con dron NO tiene todavía marco legal propio en Rumanía;
# el régimen de "operador AACR + notificación" es el del proyecto de ley pendiente en la Cámara de Diputados.

LEG_BODY = """<p>Dronele agricole se vând liber în România, iar mulți fermieri le folosesc deja. Situația legală a <strong>stropitului cu produse de protecție a plantelor</strong> este însă neclară. Iată ce se știe în noiembrie 2026, ce prevede proiectul de lege și ce poți face în siguranță până la clarificare.</p>
<div class="box info"><b>Pe scurt:</b> la nivelul UE, pulverizarea aeriană a pesticidelor este interzisă în principiu, cu derogări strict aprobate. În România nu există încă o lege specifică pentru tratamentele cu drona: proiectul adoptat de Senat în noiembrie 2025 așteaptă votul final al Camerei Deputaților. Înainte de orice tratament, cere confirmarea Oficiului Fitosanitar Județean.</div>

<h2>Regula europeană: pulverizarea aeriană este interzisă, cu derogări</h2>
<p>Directiva 2009/128/CE privind utilizarea durabilă a pesticidelor interzice, ca regulă, pulverizarea aeriană. Statele membre pot acorda derogări doar în cazuri speciale, cu un plan de aplicare aprobat de autorități. Regulile au fost scrise pentru avioane și elicoptere, cu mult înainte de apariția dronelor, iar dronele intră, deocamdată, în aceeași categorie.</p>
<p>În prezent, în România, un utilizator profesionist care vrea să aplice produse prin pulverizare aeriană trebuie să depună cereri la mai multe instituții pentru aprobarea planului de aplicare, iar autoritățile au un termen de 7 zile pentru răspuns. Pentru drone, procedura este greu de aplicat în practică.</p>

<h2>Ce spune Autoritatea Națională Fitosanitară</h2>
<p>Într-un reportaj din 30 august 2026, reprezentanții autorității fitosanitare spuneau că folosirea dronelor pentru tratamente nu este reglementată în România. Reprezentanții fermierilor descriu situația ca pe o „zonă gri”: tehnologia este folosită, dar cadrul legal nu ține pasul.</p>

<h2>Proiectul de lege: adoptat de Senat, blocat la Camera Deputaților</h2>
<p>Senatul a adoptat pe 25 noiembrie 2025, fără voturi împotrivă, un proiect care reglementează tratamentele fitosanitare cu drona. Camera Deputaților este for decizional, iar legea intră în vigoare abia după votul ei, promulgare și publicarea în Monitorul Oficial. Până la ultima noastră verificare, votul final nu avusese loc.</p>
<p>Ce ar prevedea proiectul, în forma discutată public:</p>
<ul><li>dronele agricole ar fi tratate ca echipamente agricole, nu ca aeronave speciale;</li>
<li>operatorii ar trebui să aibă certificat de competență AACR, potrivit clasei de dronă;</li>
<li>tratamentele s-ar face pe baza unei notificări la Oficiul Fitosanitar Județean, cu termen de o zi în situații urgente (invazii de dăunători, terenuri greu accesibile);</li>
<li>doar cu produse autorizate pentru aplicare cu drona și cu evidența tratamentelor.</li></ul>
<p>Asociația Industriei de Protecția Plantelor (AIPROM) a cerut amendamente, iar organizațiile de apicultori și de mediu (ROMAPIS, WWF România, Greenpeace România) au cerut prudență. Forma finală se poate schimba.</p>

<h2>Ce se schimbă la nivel european</h2>
<p>Comisia Europeană a propus modificarea directivei, astfel încât statele membre să poată acorda o derogare generală de la interdicția pulverizării aeriene pentru anumite tipuri de drone, care vor fi enumerate într-un act delegat. Până la adoptarea modificării și a actului delegat, regula generală rămâne interdicția.</p>

<h2>Regulile de zbor: AACR și categoria „specifică”</h2>
<p>Separat de legislația fitosanitară, zborul în sine este reglementat de Regulamentul (UE) 2019/947. Dronele care transportă și eliberează substanțe sau care au peste 25 kg (cum sunt modelele DJI Agras) zboară în categoria <strong>„specifică”</strong>: operatorul se înregistrează la AACR și are nevoie de o autorizație de operare, pe baza unei evaluări a riscurilor. Detalii în <a href="/atestat-pilot-drona-agricola.html">ghidul despre atestatul de pilot</a>.</p>

<h2>Ce poți face legal acum</h2>
<ul><li><strong>Monitorizarea culturilor</strong> cu drone multispectrale, pentru hărți de vigoare (NDVI), stres hidric și boli. Vezi <a href="/drona-monitorizare-culturi.html">ghidul de monitorizare</a>.</li>
<li><strong>Cartarea</strong> parcelelor și a pagubelor (inclusiv pentru asigurări).</li>
<li>Pentru orice tratament fitosanitar cu drona: <strong>întreabă în scris Oficiul Fitosanitar Județean</strong> ce procedură se aplică pentru parcela și produsul tău și păstrează răspunsul.</li></ul>

<h2>Dacă vrei să cumperi acum</h2>
<p>Mulți fermieri cumpără dronele înainte de clarificarea legii, pentru monitorizare, cartare și pentru a fi pregătiți. Este o decizie de afaceri cu un risc legal real: calculează rentabilitatea și fără tratamente fitosanitare, cere dealerului condițiile scrise de service și verifică dacă asigurarea operatorului acoperă activitatea pe care o vei face.</p>
<div class="box info">Regulile se schimbă rapid. Actualizăm acest ghid la fiecare modificare; ultima verificare: 26 noiembrie 2026. Acest ghid nu este consultanță juridică.</div>
<p class="note">Surse: Directiva 2009/128/CE; reportajul Știrile ProTV din 30 august 2026; comunicatele Senatului și ale inițiatorilor proiectului (noiembrie 2025); poziția AIPROM; propunerea Comisiei Europene COM(2025) 1021; Regulamentul (UE) 2019/947 și ghidurile AACR.</p>"""

PAGES = [
{
    'slug': 'atestat-pilot-drona-agricola',
    'date': '2026-11-26',
    'date_ro': '26 noiembrie 2026',
    'title': 'Atestat pilot dronă agricolă: ce certificate îți trebuie',
    'kind': 'article',
    'short': 'Atestat pilot dronă',
    'desc': 'Ce certificate AACR îți trebuie pentru o dronă agricolă: A1/A3, A2, STS, categoria specifică, autorizația de operare și pașii de înregistrare, explicați pe înțeles.',
    'h1': 'Atestat de pilot pentru drona agricolă: ce certificate îți trebuie',
    'lead': 'Certificatele AACR, categoriile de zbor și de ce o dronă de stropit nu se pilotează doar cu atestatul de „hobby”.',
    'body': """<p>Mulți fermieri cumpără o dronă agricolă convinși că ajunge un curs scurt sau atestatul online folosit pentru dronele de filmat. Pentru dronele de stropit și împrăștiat, regulile sunt mai stricte, pentru că sunt grele și eliberează substanțe din aer. Iată cum funcționează sistemul european, aplicat în România de Autoritatea Aeronautică Civilă Română (AACR).</p>

<h2>Cele trei categorii de zbor</h2>
<div class="tw"><table class="t"><tr><th>Categorie</th><th>Risc</th><th>Exemple</th><th>Ce îți trebuie</th></tr>
<tr><td>„Deschisă” (A1, A2, A3)</td><td>scăzut</td><td>drone de filmat, drone de monitorizare sub 25 kg, în raza vizuală</td><td>înregistrare operator + certificat A1/A3, eventual A2</td></tr>
<tr><td>„Specifică”</td><td>mediu</td><td>drone care eliberează substanțe, drone peste 25 kg, zbor dincolo de raza vizuală</td><td>declarație pe scenariu standard (STS) sau autorizație de operare de la AACR</td></tr>
<tr><td>„Certificată”</td><td>ridicat</td><td>transport de persoane, mărfuri periculoase</td><td>certificarea dronei și a operatorului</td></tr></table></div>
<p>Regula europeană (Regulamentul UE 2019/947) încadrează în categoria specifică orice zbor care <strong>eliberează material</strong> sau folosește o dronă cu masa maximă la decolare de <strong>peste 25 kg</strong>. Dronele de stropit DJI Agras îndeplinesc ambele condiții, deci intră în categoria specifică.</p>

<h2>Pasul 1: înregistrarea ca operator UAS</h2>
<p>Orice persoană fizică sau firmă care operează o dronă de acest tip se înregistrează ca operator pe platforma online a AACR și primește un număr de operator, care se afișează pe dronă. Înregistrarea este a operatorului, nu a pilotului: o fermă poate avea mai mulți piloți sub același operator.</p>

<h2>Pasul 2: certificatele de pilot</h2>
<ul><li><strong>A1/A3:</strong> curs și examen online pe platforma AACR. Este baza pentru orice altă calificare și ajunge pentru dronele mici de monitorizare zburate departe de oameni.</li>
<li><strong>A2:</strong> examen teoretic suplimentar, pentru zborul mai aproape de oameni cu drone din clasa C2.</li>
<li><strong>STS:</strong> calificare pentru scenariile standard europene STS-01 și STS-02. Examenul teoretic se dă la AACR, iar partea practică se face la o entitate recunoscută de AACR. Atenție: scenariile STS sunt doar pentru drone cu marcaj de clasă C5 sau C6 și <strong>sub 25 kg</strong>.</li></ul>

<h2>Pasul 3: autorizația de operare (pentru dronele de stropit)</h2>
<p>Pentru că dronele Agras au peste 25 kg și eliberează substanțe, nu se încadrează în scenariile STS. Operatorul are nevoie de o <strong>autorizație de operare</strong> emisă de AACR, pe baza unei evaluări a riscurilor (metodologia SORA) sau a unei evaluări predefinite (PDRA), acolo unde există una potrivită. Dosarul include manualul de operațiuni, procedurile de siguranță, zona de lucru și competențele piloților. Autorizația stabilește exact ce pregătire trebuie să aibă piloții.</p>
<p>Agenția Europeană pentru Siguranța Aviației (EASA) lucrează la extinderea unei evaluări predefinite (PDRA S-01) pentru activități agricole, ceea ce ar simplifica procedura pentru drone mai mici. Pentru dronele mari, autorizația individuală rămâne calea obișnuită.</p>
{{CARDS:dji-agras-t25p,dji-agras-t50}}

<h2>Pasul 4: partea fitosanitară, separată de cea aeronautică</h2>
<p>Certificatele AACR îți dau dreptul să zbori, nu și să aplici pesticide. Aplicarea produselor de protecție a plantelor destinate utilizatorilor profesionali cere instruirea prevăzută de legislația fitosanitară. Iar tratamentele cu drona nu au încă un cadru legal clar în România: proiectul de lege care le reglementează așteaptă votul Camerei Deputaților. Situația actualizată este în <a href="/legislatie-drone-agricole-2026.html">ghidul de legislație</a>.</p>

<h2>Ce verifici la un curs sau la un prestator</h2>
<ul><li>Entitatea de instruire este <strong>recunoscută de AACR</strong> pentru categoria specifică? Lista oficială este pe site-ul AACR.</li>
<li>Instruirea practică se face pe tipul de dronă pe care îl vei folosi?</li>
<li>La un prestator: are autorizație de operare AACR valabilă pentru tipul de lucrare și asigurare de răspundere civilă?</li>
<li>Dealerul te ajută cu dosarul de autorizare? Unii dealeri includ instruirea în pachet; cere în scris ce primești.</li></ul>

<h2>Cât durează</h2>
<p>Certificatul A1/A3 se obține online în câteva zile. Calificarea STS și, mai ales, autorizația de operare pot dura săptămâni, în funcție de complexitatea dosarului. Dacă vrei să lucrezi în sezonul următor, începe procedura iarna, nu în martie.</p>
<p>Vrei să vezi dacă merită drona proprie sau un prestator? Folosește <a href="/calculator-cost-hectar.html">calculatorul de cost pe hectar</a>.</p>
<p class="note">Surse: Regulamentul (UE) 2019/947 și Regulamentul (UE) 2020/639 (scenarii standard); EASA, pagina despre categoria specifică; ghidurile AACR privind calificarea STS și instruirea piloților la distanță. Acest ghid nu înlocuiește informațiile oficiale AACR.</p>""",
    'faq': [
        ('Ce atestat îmi trebuie pentru o dronă agricolă de stropit?',
         'Pe lângă înregistrarea ca operator la AACR și certificatul de pilot A1/A3, ai nevoie de o autorizație de operare în categoria specifică, pentru că dronele de stropit eliberează substanțe și au de obicei peste 25 kg. Autorizația stabilește pregătirea cerută piloților.'),
        ('Ajunge certificatul STS pentru o dronă DJI Agras?',
         'Nu. Scenariile standard STS sunt pentru drone cu marcaj de clasă C5 sau C6, sub 25 kg. Dronele Agras sunt mai grele, așa că au nevoie de o autorizație de operare emisă de AACR.'),
        ('Am nevoie de atestat pentru o dronă de monitorizare a culturilor?',
         'Da, cel puțin înregistrarea ca operator și certificatul A1/A3, obținute online pe platforma AACR. În funcție de clasa dronei și de cât de aproape zbori de oameni, poate fi nevoie și de certificatul A2.'),
    ],
},
{
    'slug': 'drona-monitorizare-culturi',
    'date': '2026-11-26',
    'date_ro': '26 noiembrie 2026',
    'title': 'Dronă pentru monitorizarea culturilor: NDVI și hărți',
    'kind': 'article',
    'short': 'Monitorizare culturi',
    'desc': 'Cum folosești o dronă multispectrală pentru monitorizarea culturilor: hărți NDVI, stres hidric, boli, aplicare variabilă. Ce poate DJI Mavic 3 Multispectral și cât costă.',
    'h1': 'Dronă pentru monitorizarea culturilor: hărți NDVI pe înțeles',
    'lead': 'Partea din agricultura cu drone care este deja simplă, legală și ieftină: să vezi din aer ce se întâmplă în lan.',
    'body': """<p>Când se vorbește despre drone agricole, toată lumea se gândește la stropit. Dar cea mai accesibilă utilizare, fără incertitudinile legale ale tratamentelor fitosanitare, este <strong>monitorizarea</strong>: o dronă mică zboară deasupra parcelei și face hărți care arată unde plantele cresc bine și unde au probleme, cu zile sau săptămâni înainte să se vadă cu ochiul liber.</p>

<h2>Ce este o dronă multispectrală</h2>
<p>O cameră obișnuită vede trei culori: roșu, verde, albastru. O cameră multispectrală măsoară separat și lumina din benzi pe care ochiul nu le vede, mai ales <strong>infraroșul apropiat</strong> și „marginea roșie” (red edge). Plantele sănătoase reflectă mult infraroșu și absorb roșul; plantele stresate de secetă, boli sau lipsă de azot își schimbă acest raport. Din aceste măsurători se calculează indici de vegetație.</p>

<h2>NDVI și ceilalți indici, pe scurt</h2>
<ul><li><strong>NDVI</strong> (indicele de vegetație cu diferență normalizată): cel mai folosit indice, arată vigoarea și densitatea vegetației. Pe hartă, zonele verzi sunt viguroase, cele galbene și roșii au probleme.</li>
<li><strong>NDRE</strong> (cu banda red edge): mai sensibil în culturile dese și în fazele avansate, când NDVI „se saturează”.</li>
<li><strong>Harta RGB de înaltă rezoluție:</strong> o fotografie detaliată a întregii parcele, utilă pentru goluri de răsărire, buruieni, daune de la grindină sau animale sălbatice.</li></ul>

<h2>Exemplu: DJI Mavic 3 Multispectral</h2>
<p>Mavic 3 Multispectral (Mavic 3M) este drona de monitorizare cea mai răspândită în agricultură. Are o cameră RGB de 20 MP cu senzor 4/3 și obturator mecanic, plus patru camere multispectrale de 5 MP (verde, roșu, red edge și infraroșu apropiat), cu un senzor de lumină pe partea de sus, care corectează diferențele de iluminare între zboruri. Modulul RTK oferă poziționare la nivel de centimetru, fără puncte de control la sol.</p>
<p>Producătorul indică până la 43 de minute de zbor și până la 200 de hectare cartate într-un singur zbor. În practică, cu rezerva de siguranță a bateriei, timpul util de zbor este mai mic, în jur de 25 de minute după experiența unor utilizatori academici. Drona cântărește sub 1 kg cu modulul RTK. În România, prețul orientativ este de circa 4.500 de euro.</p>
{{CARDS:dji-mavic-3-multispectral}}

<h2>Ce faci concret cu hărțile</h2>
<ol><li><strong>Fertilizare variabilă:</strong> harta NDVI se transformă într-o hartă de aplicare, iar distribuitorul de îngrășăminte (sau drona de împrăștiat) pune mai mult azot unde plantele sunt slabe și mai puțin unde sunt deja viguroase.</li>
<li><strong>Cercetare țintită în câmp:</strong> în loc să mergi pe toată parcela, mergi direct la zonele cu probleme și vezi ce se întâmplă: boală, dăunători, apă stagnantă, compactare.</li>
<li><strong>Evaluarea răsăririi:</strong> golurile din cultură se văd clar pe harta RGB, iar decizia de reînsămânțare se ia pe cifre.</li>
<li><strong>Dosare de daune:</strong> hărțile cu dată și coordonate exacte ajută la documentarea pagubelor pentru asigurări.</li></ol>

<h2>Dronă sau imagini din satelit?</h2>
<p>Imaginile din satelit (de exemplu cele gratuite Sentinel-2) au rezoluție de ordinul a 10 m pe pixel și depind de nori. Drona oferă rezoluție de câțiva centimetri, zboară sub nori și o poți trimite exact în ziua în care ai nevoie. Pentru ferme mari, o combinație funcționează bine: satelitul arată tendința generală, iar drona verifică zonele cu probleme.</p>

<h2>Ce îți trebuie legal</h2>
<p>Pentru o dronă de monitorizare sub 1 kg, de regulă zbori în categoria „deschisă”: te înregistrezi ca operator la AACR și obții online certificatul de pilot A1/A3. În funcție de clasa marcată pe dronă și de cât de aproape zbori de oameni sau de clădiri, poate fi nevoie și de certificatul A2. Verifică eticheta de clasă de pe drona ta și zonele de zbor restricționate. Detalii în <a href="/atestat-pilot-drona-agricola.html">ghidul despre atestatul de pilot</a>.</p>

<h2>Merită?</h2>
<p>Pentru o fermă de câteva sute de hectare care face fertilizare variabilă, o dronă multispectrală se poate amortiza prin economia de îngrășământ și prin problemele prinse la timp. Pentru suprafețe mici, un prestator care face zboruri de monitorizare la cerere este de obicei mai ieftin. Indiferent de variantă, contează softul: hărțile trebuie să ajungă în formatul pe care îl citește utilajul tău de aplicare.</p>
<p>Compară toate modelele de drone agricole pe <a href="/">pagina principală</a> sau citește <a href="/legislatie-drone-agricole-2026.html">situația legală a stropitului cu drona</a>.</p>
<p class="note">Surse: fișa tehnică DJI Mavic 3M (ag.dji.com, enterprise.dji.com); Universitatea din Edinburgh, flota de drone de cercetare (timp util de zbor); ghidurile AACR pentru categoria deschisă.</p>""",
    'faq': [
        ('Ce este o hartă NDVI?',
         'O hartă care arată vigoarea vegetației, calculată din lumina roșie și infraroșie reflectată de plante. Zonele cu valori mici indică plante stresate de secetă, boli, dăunători sau lipsă de nutrienți.'),
        ('Câte hectare poate monitoriza o dronă într-un zbor?',
         'Pentru DJI Mavic 3 Multispectral, producătorul indică până la 200 de hectare pe zbor. Suprafața reală depinde de înălțimea de zbor, de rezoluția dorită și de rezerva de baterie.'),
        ('Este legal să monitorizez culturile cu drona?',
         'Da. Monitorizarea nu implică aplicarea de substanțe, deci se face după regulile obișnuite de zbor: înregistrare ca operator la AACR și certificat de pilot potrivit categoriei în care zbori.'),
    ],
},
]

# Correcciones en páginas existentes, sin reescribir el archivo grande.
import site_dronaagricola as _s
_OLD_BOX = ('<b>Ce spune legea în 2026.</b> Aplicarea produselor de protecție a plantelor cu drona se face cu operatori '
            'autorizați de AACR și pe baza unei notificări la Oficiul Fitosanitar Județean.')
_NEW_BOX = ('<b>Ce spune legea în 2026.</b> Tratamentele fitosanitare cu drona nu au încă un cadru legal clar în România: '
            'proiectul de lege adoptat de Senat așteaptă votul Camerei Deputaților. Monitorizarea și cartarea culturilor se fac '
            'după regulile obișnuite de zbor AACR.')
_CARDS = ('<a class="c" href="/atestat-pilot-drona-agricola.html"><span class="tag">AACR</span><b>Atestat de pilot pentru drona agricolă</b><span>Ce certificate și autorizații îți trebuie.</span></a>\n'
          '<a class="c" href="/drona-monitorizare-culturi.html"><span class="tag">Monitorizare</span><b>Dronă pentru monitorizarea culturilor</b><span>Hărți NDVI, fertilizare variabilă.</span></a>\n')
_OLD_FAQ_Q = 'Am voie să stropesc cu drona în România?'
_NEW_FAQ_A = ('Situația nu este clară. Regulile UE interzic în principiu pulverizarea aeriană, iar în România nu există încă o lege '
              'specifică pentru tratamentele cu drona: proiectul adoptat de Senat în noiembrie 2025 așteaptă votul Camerei Deputaților. '
              'Înainte de orice tratament, cere în scris confirmarea Oficiului Fitosanitar Județean.')
for _p in _s.SITE['pages']:
    if _p['slug'] == 'index':
        _p['body'] = _p['body'].replace(_OLD_BOX, _NEW_BOX)
        _p['body'] = _p['body'].replace('<span>AACR, notificarea fitosanitară și ce se schimbă.</span>',
                                        '<span>Ce e legal acum și ce prevede proiectul de lege.</span>')
        if '/drona-monitorizare-culturi.html' not in _p['body']:
            _p['body'] = _p['body'].replace('<div class="cards">\n', '<div class="cards">\n' + _CARDS, 1)
        _p['faq'] = [(q, _NEW_FAQ_A if q == _OLD_FAQ_Q else a) for q, a in _p.get('faq', [])]
    if _p['slug'] == 'legislatie-drone-agricole-2026':
        _p['body'] = LEG_BODY
        _p['date_ro'] = '26 noiembrie 2026'
        _p['title'] = 'Este legal stropitul cu drona în România? (2026)'
        _p['desc'] = ('Situația legală a dronelor agricole în România, noiembrie 2026: interdicția UE la pulverizarea aeriană, '
                      'proiectul de lege blocat la Camera Deputaților, regulile AACR și ce poți face legal acum.')
        _p['h1'] = 'Este legal stropitul cu drona în România? Situația în 2026'
        _p['lead'] = 'Ce spune legea acum, ce prevede proiectul adoptat de Senat și ce poți face în siguranță până la clarificare.'

# --- 30 nov 2026: prioridad dronaagricola (Search Console: "drona agricola" pos. 14,5; Agras T50/T25; "drona agricola pret")
_PRICE_SEC = '''<section class="sec" id="preturi"><h2>Cât costă o dronă agricolă în 2026</h2>
<p>Prețul unei drone agricole în România pornește de la circa 10.000 de euro pentru un model compact și urcă spre 60.000 de euro pentru pachetele mari, cu baterii suplimentare, generator și stație RTK. Iată de unde pornești pentru fiecare model:</p>
<div class="tw"><table class="t"><tr><th>Model</th><th>Rezervor stropit</th><th>Preț orientativ în România</th><th>Pentru cine</th></tr>
<tr><td><a href="/dji-agras-t25p.html">DJI Agras T25P</a></td><td>20 L</td><td>de la ~10.100 € (pachet cu 2 baterii)</td><td>vii, livezi, ferme sub ~200 ha</td></tr>
<tr><td><a href="/dji-agras-t50.html">DJI Agras T50</a></td><td>40 L</td><td>de la ~15.500 € (3 baterii și generator)</td><td>ferme de câteva sute de hectare, prestatori</td></tr>
<tr><td><a href="/dji-agras-t55.html">DJI Agras T55</a></td><td>50 L</td><td>la cerere (lansat în iulie 2026)</td><td>ferme medii și mari</td></tr>
<tr><td><a href="/dji-agras-t70p.html">DJI Agras T70P</a></td><td>70 L</td><td>la cerere</td><td>prestatori, peste 1.000 ha pe an</td></tr>
<tr><td><a href="/dji-agras-t100.html">DJI Agras T100</a></td><td>100 L</td><td>la cerere</td><td>suprafețe foarte mari, flote</td></tr>
<tr><td><a href="/dji-mavic-3-multispectral.html">DJI Mavic 3 Multispectral</a></td><td>nu stropește (cartografiere)</td><td>~4.500 €</td><td>hărți NDVI, doză variabilă</td></tr></table></div>
<p class="note">Prețuri orientative din ofertele publicate de dealeri, fără garanție. TVA-ul, reducerile și conținutul pachetului diferă de la un dealer la altul.</p>
<p>Ce intră în pachet, costurile pe care nu le vezi în ofertă și un calcul de amortizare găsești în ghidul <a href="/cat-costa-o-drona-agricola.html">cât costă o dronă agricolă</a>. Dacă eziți între modele, citește <a href="/dji-agras-comparatie.html">comparația DJI Agras T25P, T50, T55, T70P și T100</a>.</p></section>
'''
_HOME_FAQ_ADD = [
    ('Ce dronă agricolă e potrivită pentru o fermă mică?',
     'Pentru vii, livezi și ferme de până la circa 200 de hectare tratate pe an, o dronă compactă precum DJI Agras T25P (20 L) e suficientă și o poate opera un singur om. Sub câteva sute de hectare, de multe ori iese mai ieftin un prestator; verifică în calculatorul de cost pe hectar.'),
    ('Merită o dronă agricolă second-hand?',
     'Poate merita, dar verifică numărul de cicluri al bateriilor, istoricul de zbor, garanția rămasă și dacă drona poate fi transferată pe contul tău în aplicația DJI. Bateriile sunt cea mai scumpă piesă de schimb, așa că o dronă ieftină cu baterii uzate poate ieși scumpă.'),
]

_COST_BODY = '''<p>O dronă agricolă costă în România între circa 10.000 de euro, pentru un model compact ca DJI Agras T25P, și aproximativ 60.000 de euro pentru un pachet mare cu baterii, generator și stație RTK. Diferența nu vine doar din dronă: vine din <strong>pachet</strong>. Câte baterii primești, ce încărcător, dacă ai generator, RTK, instruire și service fac diferența dintre o dronă care lucrează toată ziua și una care stă la sol.</p>

<h2>Prețuri pe modele în 2026</h2>
<div class="tw"><table class="t"><tr><th>Model</th><th>Rezervor stropit</th><th>Preț orientativ</th><th>Ce include de obicei</th></tr>
<tr><td><a href="/dji-agras-t25p.html">DJI Agras T25P</a></td><td>20 L</td><td>de la ~10.100 €</td><td>dronă și 2 baterii, fără generator</td></tr>
<tr><td><a href="/dji-agras-t50.html">DJI Agras T50</a></td><td>40 L</td><td>de la ~15.500 €</td><td>dronă, 3 baterii, încărcare și generator (înainte de reduceri)</td></tr>
<tr><td><a href="/dji-agras-t55.html">DJI Agras T55</a></td><td>50 L</td><td>la cerere</td><td>model lansat la 1 iulie 2026, ofertă de la dealer</td></tr>
<tr><td><a href="/dji-agras-t70p.html">DJI Agras T70P</a></td><td>70 L</td><td>la cerere</td><td>pachete pentru prestatori</td></tr>
<tr><td><a href="/dji-agras-t100.html">DJI Agras T100</a></td><td>100 L</td><td>la cerere, pachetele mari ajung spre ~60.000 €</td><td>dronă, stație C12000, 3 baterii, RTK, generator trifazat</td></tr>
<tr><td><a href="/xag-p150-max.html">XAG P150 Max</a></td><td>80 L</td><td>la cerere (în SUA, kitul de bază ~21.700 $)</td><td>de la distribuitorii XAG</td></tr>
<tr><td><a href="/dji-mavic-3-multispectral.html">DJI Mavic 3 Multispectral</a></td><td>nu stropește</td><td>~4.500 €</td><td>dronă de cartografiere cu RTK</td></tr></table></div>
<p class="note">Prețuri orientative din ofertele publicate în România și în UE. Unele sunt fără TVA, altele cu TVA; cere întotdeauna oferta scrisă cu TVA inclus. Un exemplu public: o ofertă din octombrie 2026 pornea de la 9.138,30 euro fără TVA pentru un pachet de dronă compactă.</p>

<h2>Ce primești într-un pachet complet</h2>
<p>Ca exemplu, pachetul DJI Agras T50 al unui dealer autorizat din România cuprinde:</p>
<ul><li>drona și stația de încărcare;</li>
<li>3 baterii inteligente de zbor;</li>
<li>telecomanda cu 2 baterii externe;</li>
<li>suportul pentru baterii, geanta și kitul de accesorii;</li>
<li>sistemul de împrăștiere pentru granule;</li>
<li>o licență DJI Terra Agriculture pe un an.</li></ul>
<p>Pentru modelele mari (de exemplu T100), pachetul poate include și stația de încărcare C12000, modulul 4G, un repetor de semnal, stația RTK mobilă și un generator trifazat. Când compari oferte, pune-le una lângă alta pe aceste componente, nu doar pe prețul dronei.</p>

<h2>Costurile pe care nu le vezi în ofertă</h2>
<ul><li><strong>Bateriile.</strong> Au un număr limitat de cicluri și sunt cea mai scumpă piesă de schimb. Cu 2 baterii lucrezi cu pauze; cu 3 sau 4 drona zboară aproape continuu.</li>
<li><strong>Energia pe câmp.</strong> Încărcarea rapidă cere un generator puternic: stația DJI C10000 are 9.000 W. Fără generator potrivit, pierzi ore pe zi.</li>
<li><strong>RTK.</strong> Pentru trasee precise ai nevoie de stație RTK proprie sau de abonament la o rețea de corecții.</li>
<li><strong>Atestatul de pilot.</strong> Cursurile și examenul pentru operator; detalii în ghidul <a href="/atestat-pilot-drona-agricola.html">atestat de pilot pentru drona agricolă</a>.</li>
<li><strong>Asigurarea</strong> de răspundere civilă față de terți.</li>
<li><strong>Service-ul și piesele</strong>: elice, duze, pompe. Întreabă cât durează o reparație în sezon și dacă dealerul are dronă la schimb.</li>
<li><strong>Transportul</strong>: dronele mari, generatorul și rezervoarele de apă cer o autoutilitară sau o remorcă.</li></ul>

<h2>Exemplu de calcul: se amortizează?</h2>
<p>Să luăm o fermă care tratează 300 de hectare de 4 ori pe an, adică 1.200 de hectare-tratament. Presupunem un pachet de 250.000 de lei cu TVA, amortizat în 5 ani, un cost de operare de 25 lei/ha (energie, piese, operator) și un prestator care cere 80 lei/ha.</p>
<div class="tw"><table class="t"><tr><th>Element</th><th>Calcul</th><th>Rezultat</th></tr>
<tr><td>Amortizare pe an</td><td>250.000 lei / 5 ani</td><td>50.000 lei</td></tr>
<tr><td>Amortizare pe hectar</td><td>50.000 lei / 1.200 ha</td><td>~42 lei/ha</td></tr>
<tr><td>Cost total dronă proprie</td><td>42 + 25 lei/ha</td><td>~67 lei/ha</td></tr>
<tr><td>Prestator</td><td>din oferta primită</td><td>80 lei/ha</td></tr>
<tr><td>Prag de rentabilitate</td><td>50.000 lei / (80 − 25) lei/ha</td><td>~910 ha-tratament pe an</td></tr></table></div>
<p>În acest exemplu, drona proprie devine mai ieftină decât prestatorul peste circa 910 hectare-tratament pe an. Sub acest prag, prestatorul câștigă. Cifrele sunt ipoteze de lucru, nu prețuri de piață: pune-le pe ale tale în <a href="/calculator-cost-hectar.html">calculatorul de cost pe hectar</a>.</p>

<h2>Dronă agricolă second-hand: la ce să fii atent</h2>
<p>Pe site-urile de anunțuri apar și drone folosite; de exemplu, un DJI Agras T50 a fost listat în iulie 2026 la circa 63.000 de lei. Înainte să cumperi:</p>
<ul><li>cere numărul de cicluri al fiecărei baterii și istoricul de zbor din aplicație;</li>
<li>verifică dacă drona și bateriile pot fi transferate pe contul tău DJI;</li>
<li>întreabă de garanție, de factură și de ultima revizie;</li>
<li>testează pompa, duzele și sistemul de împrăștiere înainte de plată.</li></ul>

<h2>Cum ceri o ofertă corectă</h2>
<ol><li>Spune dealerului suprafața tratată pe an, culturile și forma parcelelor.</li>
<li>Cere prețul cu TVA și lista completă a pachetului: baterii, încărcare, generator, RTK, licențe.</li>
<li>Întreabă de instruire, de termenul de intervenție în sezon și de piesele în stoc.</li>
<li>Întreabă de finanțare: unii dealeri oferă consultanță pentru leasing sau credit.</li>
<li>Verifică situația legală a tratamentelor cu drona în <a href="/legislatie-drone-agricole-2026.html">ghidul de legislație</a> înainte să plătești.</li></ol>
<div class="box info">Nu ești sigur ce model ți se potrivește? Vezi <a href="/dji-agras-comparatie.html">comparația DJI Agras</a> sau completează formularul de pe <a href="/">pagina principală</a> și te punem în legătură cu un dealer sau un prestator din zona ta.</div>
<p class="note">Surse: pagina DJI Agras T50 a dealerului Agricover (conținutul pachetului); fișele oficiale DJI Agriculture (ag.dji.com); ofertele publicate de dealerii din România; un anunț OLX din iulie 2026 pentru prețul second-hand. Actualizat la 30 noiembrie 2026.</p>
'''
_COST_FAQ = [
    ('Cât costă cea mai ieftină dronă agricolă?',
     'Un pachet cu o dronă compactă (20 L, de exemplu DJI Agras T25P) pornește în România de la circa 9.100–10.100 de euro, în funcție de dealer, de TVA și de numărul de baterii.'),
    ('Cât costă un DJI Agras T50 în România?',
     'Ofertele publicate pornesc de la circa 15.500 de euro pentru pachetul cu 3 baterii și generator, înainte de reduceri. Pe piața second-hand, un T50 a fost listat în iulie 2026 la circa 63.000 de lei.'),
    ('De la câte hectare merită o dronă proprie?',
     'Depinde de prețul pachetului și de oferta prestatorilor. Într-un exemplu cu pachet de 250.000 de lei și prestator la 80 lei/ha, pragul este în jur de 900 de hectare-tratament pe an. Sub prag, prestatorul iese mai ieftin.'),
]

_AGRAS_BODY = '''<p>DJI domină piața dronelor agricole, iar în România gama Agras se vinde prin dealeri autorizați. În 2026 contează cinci modele: <a href="/dji-agras-t25p.html">T25P</a>, <a href="/dji-agras-t50.html">T50</a>, <a href="/dji-agras-t55.html">T55</a>, <a href="/dji-agras-t70p.html">T70P</a> și <a href="/dji-agras-t100.html">T100</a>. Mai jos găsești diferențele care contează în câmp, cum se compară T25 cu T25P și T50 cu noul T55, și ce model se potrivește suprafeței tale.</p>

<h2>Gama DJI Agras 2026 pe scurt</h2>
<div class="tw"><table class="t"><tr><th>Model</th><th>Stropit</th><th>Debit maxim</th><th>Lățime stropit</th><th>Împrăștiere</th><th>Preț orientativ</th></tr>
<tr><td>T25P</td><td>20 L</td><td>24 L/min (4 duze)</td><td>4–7 m</td><td>25 kg</td><td>de la ~10.100 €</td></tr>
<tr><td>T50</td><td>40 L</td><td>24 L/min (4 duze)</td><td>4–11 m</td><td>50 kg, până la 108 kg/min</td><td>de la ~15.500 €</td></tr>
<tr><td>T55</td><td>50 L</td><td>50 L/min (4 duze)</td><td>4–11 m</td><td>55 kg, până la 400 kg/min</td><td>la cerere</td></tr>
<tr><td>T70P</td><td>70 L</td><td>40 L/min</td><td>—</td><td>rezervor 100 L, până la 400 kg/min</td><td>la cerere</td></tr>
<tr><td>T100</td><td>100 L</td><td>40 L/min (4 duze)</td><td>5–13 m</td><td>rezervor 150 L, până la 400 kg/min</td><td>la cerere</td></tr></table></div>
<p class="note">Date din fișele oficiale DJI Agriculture; prețuri orientative din ofertele publicate în România. Verifică fișa tehnică și configurația exactă la dealer.</p>

<h2>DJI Agras T25P: compactă, pentru un singur om</h2>
<p>T25P duce 20 kg de soluție sau 25 kg de granule și se pliază suficient de mult cât să încapă într-o mașină obișnuită. E gândită pentru vii, livezi, parcele mici și terenuri în pantă, unde o dronă mare pierde timp la întoarceri. Are lățime de stropit de 4–7 m și Safety System 3.0 pentru ocolirea obstacolelor.</p>
<p><strong>Pentru cine:</strong> ferme sub circa 200 de hectare tratate pe an, viticultori, pomicultori și prestatori la început de drum. Detalii și ofertă pe <a href="/dji-agras-t25p.html">pagina DJI Agras T25P</a>.</p>

<h2>T25 sau T25P: care e diferența?</h2>
<p>Agras T25 a fost lansat în aprilie 2024, împreună cu T50. T25P a fost lansat global în iulie 2025 și a ajuns la dealerii din Europa în noiembrie 2025. Păstrează designul compact și pliabil al lui T25, cu aceeași sarcină de stropit de 20 kg, dar primește:</p>
<ul><li>un sistem de împrăștiere nou, cu șnec de precizie (Spreading System 4.0), pentru 25 kg de granule;</li>
<li>Safety System 3.0, cu detecție mai bună a obstacolelor;</li>
<li>urmărirea terenului pe pante mari.</li></ul>
<p>Dacă găsești un T25 nou la preț bun, rămâne o dronă capabilă. Pentru o achiziție nouă în 2026, T25P este varianta actuală, cu piese și suport pe termen mai lung.</p>

<h2>DJI Agras T50: calul de povară al fermelor mari</h2>
<p>T50 este modelul cel mai vândut al gamei. Duce 40 L de soluție sau 50 kg de granule, stropește pe 4–11 m și, după producător, ajunge până la 21,3 ha/oră pe teren drept. În practică, cu realimentări, schimburi de baterii și parcele neregulate, randamentul real e mai mic. Are radare față și spate și vedere binoculară, deci urmărește terenul și ocolește obstacolele în mod automat.</p>
<p><strong>Pentru cine:</strong> culturi mari (cereale, floarea-soarelui, porumb, rapiță), ferme de câteva sute de hectare și prestatori. Vezi <a href="/dji-agras-t50.html">pagina DJI Agras T50</a>.</p>

<h2>T50 sau T55: merită noul model?</h2>
<p>DJI Agras T55 a fost lansat la 1 iulie 2026 ca urmaș al T50. Diferențele principale:</p>
<div class="tw"><table class="t"><tr><th></th><th>T50</th><th>T55</th></tr>
<tr><td>Rezervor stropit</td><td>40 L</td><td>50 L</td></tr>
<tr><td>Debit maxim stropit</td><td>24 L/min</td><td>50 L/min</td></tr>
<tr><td>Împrăștiere</td><td>50 kg, până la 108 kg/min</td><td>55 kg, până la 400 kg/min</td></tr>
<tr><td>Ridicare de sarcini</td><td>—</td><td>40 kg, cablu de 10 m</td></tr>
<tr><td>Greutate cu baterie</td><td>52 kg</td><td>45 kg</td></tr></table></div>
<p>T55 câștigă clar la fertilizare granulară și la tratamentele cu volum mare de soluție. Dacă faci mai ales erbicidări și fungicide cu volume mici, un T50 la preț redus rămâne o alegere foarte bună. Vezi <a href="/dji-agras-t55.html">pagina DJI Agras T55</a>.</p>

<h2>DJI Agras T70P și T100: pentru prestatori și suprafețe mari</h2>
<p><strong>T70P</strong> are rezervor de 70 L, debit de 40 L/min și viteză de lucru de până la 20 m/s. E făcut pentru prestatorii care vor multe hectare pe zi cu o singură dronă. <strong>T100</strong> este vârful gamei: 100 L la stropit, 150 L la împrăștiere, lățime de până la 13 m, LiDAR și posibilitatea de a ridica 80 kg. Ambele cer generator trifazat, mai multe baterii și o echipă la sol. Detalii pe paginile <a href="/dji-agras-t70p.html">T70P</a> și <a href="/dji-agras-t100.html">T100</a>.</p>

<h2>Ce model alegi după suprafață</h2>
<div class="tw"><table class="t"><tr><th>Suprafață tratată pe an</th><th>Recomandare</th></tr>
<tr><td>Sub ~200 ha, vii, livezi, pante</td><td>T25P sau un prestator</td></tr>
<tr><td>200–1.000 ha, culturi mari</td><td>T50 sau T55</td></tr>
<tr><td>Peste 1.000 ha, prestări</td><td>T70P, T100 sau două drone mai mici</td></tr></table></div>
<p>Înainte de alegere, verifică patru lucruri:</p>
<ol><li><strong>Forma parcelelor.</strong> Pe parcele mici și neregulate, o dronă mare pierde avantajul, pentru că oricum întoarce și realimentează des.</li>
<li><strong>Volumul de soluție la hectar.</strong> La volume mari, rezervorul și debitul contează mai mult decât viteza.</li>
<li><strong>Logistica.</strong> Dronele mari cer generator, apă la margine de câmp și cel puțin doi oameni.</li>
<li><strong>Service-ul local.</strong> Un sezon pierdut costă mai mult decât diferența de preț dintre modele.</li></ol>

<h2>Alternative la DJI</h2>
<p>Principalul rival este <a href="/xag-p150-max.html">XAG P150 Max</a>, cu rezervor de 80 L și posibilitatea ca un singur pilot să conducă două drone. Pentru cartografiere, <a href="/dji-mavic-3-multispectral.html">DJI Mavic 3 Multispectral</a> face hărțile NDVI pe care drona de stropit le folosește la aplicarea cu doză variabilă.</p>
<div class="box info">Prețurile pe pachete și costurile ascunse sunt în ghidul <a href="/cat-costa-o-drona-agricola.html">cât costă o dronă agricolă</a>. Ca să vezi dacă drona proprie se amortizează la suprafața ta, folosește <a href="/calculator-cost-hectar.html">calculatorul de cost pe hectar</a>.</div>
<p class="note">Surse: fișele oficiale DJI Agriculture pentru T25P, T50, T55, T70P și T100 (ag.dji.com); comunicatele DJI din iulie și noiembrie 2025 despre lansarea T100, T70P și T25P; ofertele publicate de dealerii din România. Actualizat la 30 noiembrie 2026.</p>
'''
_AGRAS_FAQ = [
    ('Care este diferența dintre DJI Agras T25 și T25P?',
     'Ambele duc 20 kg la stropit și au același design compact. T25P, lansat în 2025, adaugă un sistem de împrăștiere cu șnec de 25 kg (Spreading System 4.0) și Safety System 3.0. Pentru o achiziție nouă în 2026, T25P este varianta actuală.'),
    ('DJI Agras T50 sau T55?',
     'T55 (iulie 2026) are 50 L în loc de 40 L, debit de până la 50 L/min și împrăștie până la 400 kg/min, deci e mai bun la fertilizare și la volume mari. Pentru erbicidări și fungicide cu volum mic, un T50 la preț bun rămâne o alegere solidă.'),
    ('Câte hectare face pe oră un DJI Agras T50?',
     'Producătorul indică până la 21,3 ha/oră pe teren drept. În practică, cu realimentări, schimburi de baterii și parcele neregulate, randamentul este mai mic; folosește o valoare prudentă în calcule.'),
]

for _p in _s.SITE['pages']:
    if _p['slug'] == 'index':
        _p['title'] = 'Drona agricolă 2026: prețuri, modele DJI Agras, comparație'
        _p['desc'] = ('Ce dronă agricolă alegi în 2026 și cât costă în România: DJI Agras T25P, T50, T55, T70P, T100, '
                      'XAG P150 Max și Mavic 3M, cu prețuri, specificații și dealeri.')
        _p['h1'] = 'Drone agricole 2026: ce dronă agricolă alegi și cât costă'
        if 'id="preturi"' not in _p['body']:
            _p['body'] = _p['body'].replace('<section class="sec"><h2>Cum alegi în 3 întrebări</h2>',
                                            _PRICE_SEC + '<section class="sec"><h2>Cum alegi în 3 întrebări</h2>', 1)
        _qs = [q for q, a in _p.get('faq', [])]
        _p['faq'] = list(_p.get('faq', [])) + [x for x in _HOME_FAQ_ADD if x[0] not in _qs]
        _p['modified'] = '2026-11-30'
    if _p['slug'] == 'cat-costa-o-drona-agricola':
        _p['body'] = _COST_BODY
        _p['faq'] = _COST_FAQ
        _p['title'] = 'Drona agricolă preț 2026: cât costă și ce primești'
        _p['desc'] = ('Cât costă o dronă agricolă în România în 2026: prețuri DJI Agras de la ~10.100 €, ce conține pachetul, '
                      'costuri ascunse, second-hand și calcul de amortizare.')
        _p['h1'] = 'Cât costă o dronă agricolă în 2026: prețuri și pachete'
        _p['lead'] = 'Prețuri pe modele, ce primești în pachet, costurile pe care nu le vezi și când se amortizează.'
        _p['modified'] = '2026-11-30'
        _p['date_ro'] = '30 noiembrie 2026'
    if _p['slug'] == 'dji-agras-comparatie':
        _p['body'] = _AGRAS_BODY
        _p['faq'] = _AGRAS_FAQ
        _p['title'] = 'DJI Agras T25P, T50, T55, T70P, T100: comparație 2026'
        _p['desc'] = ('Comparația DJI Agras 2026: T25P, T50, T55, T70P și T100. Rezervor, debit, împrăștiere, prețuri, '
                      'T25 vs T25P, T50 vs T55 și ce model alegi după suprafață.')
        _p['h1'] = 'DJI Agras T25P, T50, T55, T70P și T100: ce model alegi'
        _p['lead'] = 'Specificațiile care contează în câmp, diferențele dintre generații și recomandarea pe suprafețe.'
        _p['modified'] = '2026-11-30'
        _p['date_ro'] = '30 noiembrie 2026'

# --- 1 dic 2026: formulario de peticion de oferta (leads) en fichas de producto y guias
def _lead_box(what, slug):
    return ('<div class="box info" id="oferta" style="margin-top:28px"><h2 style="margin-top:0">Cere oferte pentru ' + what + '</h2>'
            '<p>Spune-ne județul și suprafața. Te punem în legătură cu dealeri autorizați și prestatori din zona ta. Gratuit și fără obligații.</p>'
            '<form action="https://formspree.io/f/mjywywjw" method="POST">'
            '<input type="hidden" name="_subject" value="Cerere oferta DronaAgricola: ' + what + '">'
            '<input type="hidden" name="pagina" value="' + slug + '">'
            '<div class="grid3"><div><label class="f" for="j_' + slug + '">Județ</label><input id="j_' + slug + '" name="judet" type="text" required></div>'
            '<div><label class="f" for="h_' + slug + '">Hectare</label><input id="h_' + slug + '" name="hectare" type="number" min="1" required></div>'
            '<div><label class="f" for="e_' + slug + '">E-mail</label><input id="e_' + slug + '" name="email" type="email" required></div></div>'
            '<div class="grid2" style="margin-top:10px"><div><label class="f" for="i_' + slug + '">Ce te interesează</label><select id="i_' + slug + '" name="interes">'
            '<option>Cumpăr dronă</option><option>Prestator (stropit cu drona)</option><option>Cartografiere / monitorizare</option></select></div>'
            '<div><label class="f" for="t_' + slug + '">Telefon (opțional)</label><input id="t_' + slug + '" name="telefon" type="text" inputmode="tel"></div></div>'
            '<p class="note">Datele sunt folosite doar pentru a-ți răspunde și a te pune în legătură cu un dealer sau prestator, conform '
            '<a href="/politica-confidentialitate.html">politicii de confidențialitate</a>.</p>'
            '<button class="btn" type="submit">Trimite cererea</button></form></div>')

for _x in _s.SITE['products']:
    if 'id="oferta"' not in _x.get('desc', ''):
        _x['desc'] = _x['desc'] + '\n' + _lead_box(_x['name'], _x['slug'])
for _p in _s.SITE['pages']:
    if _p.get('kind') in ('article', 'tool') and 'id="oferta"' not in _p.get('body', ''):
        _p['body'] = _p['body'] + '\n' + _lead_box('o dronă agricolă', _p['slug'])
for _p in PAGES:
    if 'id="oferta"' not in _p.get('body', ''):
        _p['body'] = _p['body'] + '\n' + _lead_box('o dronă agricolă', _p['slug'])

# --- 2 dic 2026: model RoboAsig: caseta de oferta sus duce la formularul de cerere oferta
_s.SITE['top_offer'] = {'text': '<b>Vrei prețuri reale pentru zona ta?</b> Spune-ne județul și suprafața și te punem în legătură cu dealeri și prestatori. Gratuit.',
                        'href': '#oferta', 'btn': 'Cere oferte'}

# --- 3 dic 2026: pagina noua „drona pentru erbicidat” + calculatorul cost/hectar extins
_ERB_BODY = """<p>„Drona pentru erbicidat” este una dintre cele mai căutate expresii despre dronele agricole. Fermierii vor să știe trei lucruri: dacă drona face treaba unui erbicidator, cât costă la hectar și dacă e legal. Mai jos ai răspunsurile, cu cifrele producătorilor și cu situația legală la zi.</p>
<div class="box info"><b>Pe scurt, despre legalitate (decembrie 2026):</b> Senatul a adoptat pe 25 noiembrie 2025 proiectul care reglementează tratamentele fitosanitare cu drona, dar legea are nevoie și de votul final al Camerei Deputaților, apoi de promulgare. Până atunci nu există un cadru legal clar, iar la nivelul UE pulverizarea aeriană este interzisă în principiu. Înainte de orice tratament, cere în scris confirmarea Oficiului Fitosanitar Județean. Detalii în <a href="/legislatie-drone-agricole-2026.html">ghidul de legislație</a>.</div>

<h2>Cum erbicidează o dronă</h2>
<p>O dronă de stropit zboară automat pe un traseu planificat, la 2–4 m deasupra culturii, și pulverizează prin duze centrifugale. Trei lucruri o deosebesc de un erbicidator clasic:</p>
<ul><li><strong>Volum foarte mic de soluție.</strong> Drona lucrează de obicei cu zeci de litri de soluție la hectar, nu cu sute. Un fermier din Republica Moldova care a comparat cele două metode pe același lan de grâu a lucrat cu circa 10 L de apă la hectar cu drona și cu circa 200 L cu tractorul. Doza de substanță activă rămâne cea de pe etichetă; se schimbă doar apa.</li>
<li><strong>Nu calcă lanul.</strong> Nu lasă urme de roți și poate intra după ploaie, când terenul nu ține tractorul.</li>
<li><strong>Picături reglabile.</strong> La modelele DJI Agras picătura se reglează între 50 și 500 μm. Pentru erbicide se aleg de regulă picături mai mari, care sunt luate mai puțin de vânt.</li></ul>

<h2>Dronă sau erbicidator: comparația</h2>
<div class="tw"><table class="t"><tr><th></th><th>Dronă de stropit (ex. Agras T50)</th><th>Erbicidator tractat</th></tr>
<tr><td>Lățime de lucru</td><td>4–11 m</td><td>de obicei 12–36 m (rampă)</td></tr>
<tr><td>Volum de soluție</td><td>zeci de L/ha</td><td>de obicei 100–300 L/ha</td></tr>
<tr><td>Randament</td><td>până la ~21 ha/oră pe teren drept, după producător; mai puțin în practică</td><td>lățime × viteză (ex. 24 m × 8 km/h ≈ 19 ha/oră teoretic), minus întoarceri și alimentări</td></tr>
<tr><td>Compactare, urme în lan</td><td>nu</td><td>da</td></tr>
<tr><td>Teren umed sau în pantă</td><td>poate lucra; urmărește terenul</td><td>limitat</td></tr>
<tr><td>Risc de derivă</td><td>mai mare, crește cu înălțimea și vântul</td><td>mai mic, rampa e aproape de sol</td></tr>
<tr><td>Situație legală (RO, 2026)</td><td>neclară, lege în Parlament</td><td>reglementat</td></tr></table></div>
<p>Pe scurt: pe parcele mari și plane, cu tractorul deja plătit, erbicidatorul rămâne greu de bătut. Drona câștigă pe parcele mici sau neregulate, pe pante, pe teren umed și acolo unde urmele de roți costă recoltă.</p>

<h2>Erbicidare localizată (spot spraying)</h2>
<p>Cea mai mare economie nu vine din apă, ci din erbicid. O dronă de cartografiere, cum e <a href="/dji-mavic-3-multispectral.html">DJI Mavic 3 Multispectral</a>, face harta lanului, iar drona de stropit aplică erbicid doar pe zonele cu buruieni. Într-un studiu de caz DJI din Ungaria, la combaterea pălămidei, această metodă a redus cantitatea de erbicid la jumătate. Funcționează bine pentru buruieni care cresc în vetre; când buruienile sunt peste tot, avantajul scade. Pe larg, în ghidul despre <a href="/drona-monitorizare-culturi.html">monitorizarea culturilor cu drona</a>.</p>

<h2>Ce să verifici înainte de un tratament</h2>
<ol><li><strong>Eticheta produsului.</strong> Verifică dacă eticheta permite aplicarea cu drona sau aeriană. Nu orice erbicid omologat pentru tractor e omologat și pentru dronă.</li>
<li><strong>Vântul și culturile vecine.</strong> Erbicidele totale sau hormonale pot afecta via, livada sau grădina vecinului. Nu zbura pe vânt, păstrează distanța față de culturile sensibile și alege picături mari.</li>
<li><strong>Stupinele din zonă.</strong> Apicultorii sunt printre cei mai critici față de stropitul aerian; anunță-i din timp, chiar dacă erbicidele nu sunt insecticide.</li>
<li><strong>Operatorul.</strong> Drona de stropit se pilotează în categoria „specifică”, cu certificat AACR. Vezi <a href="/atestat-pilot-drona-agricola.html">ce atestat îți trebuie</a>.</li>
<li><strong>Confirmarea scrisă de la Oficiul Fitosanitar Județean</strong>, până când legea e votată.</li></ol>

<h2>Cât costă erbicidatul cu drona</h2>
<p>Ai două variante: plătești un prestator la hectar sau cumperi drona. Prețul unui pachet complet pornește de la circa 10.000 de euro pentru un model compact și ajunge la peste 50.000 de euro pentru unul mare (detalii în <a href="/cat-costa-o-drona-agricola.html">cât costă o dronă agricolă</a>). Prețurile prestatorilor diferă mult de la o zonă la alta, de aceea nu publicăm un tarif „de piață”: cere două-trei oferte și pune cifrele în <a href="/calculator-cost-hectar.html">calculatorul de cost pe hectar</a>. Acolo vezi de la câte hectare tratate pe an merită drona proprie.</p>

<h2>Ce dronă alegi pentru erbicidat</h2>
<ul><li><strong>Sub ~100 ha, parcele mici, vii, livezi:</strong> un model compact, ca <a href="/dji-agras-t25p.html">DJI Agras T25P</a>.</li>
<li><strong>Ferme medii și prestatori la început de drum:</strong> <a href="/dji-agras-t50.html">Agras T50</a> sau <a href="/dji-agras-t55.html">T55</a>.</li>
<li><strong>Suprafețe mari, prestatori:</strong> <a href="/dji-agras-t100.html">Agras T100</a> sau <a href="/xag-p150-max.html">XAG P150 Max</a>.</li></ul>
<p>Toate modelele, față în față, sunt în <a href="/dji-agras-comparatie.html">comparația DJI Agras</a>.</p>
"""
_ERB_FAQ = [
    ('Pot erbicida legal cu drona în România?', 'Situația nu este clară. Proiectul de lege adoptat de Senat pe 25 noiembrie 2025 așteaptă votul final al Camerei Deputaților, iar regulile UE interzic în principiu pulverizarea aeriană. Înainte de orice tratament, cere în scris confirmarea Oficiului Fitosanitar Județean.'),
    ('Câtă soluție folosește drona la hectar?', 'De obicei zeci de litri pe hectar, față de 100–300 L la un erbicidator clasic. Doza de substanță activă rămâne cea de pe eticheta produsului; se reduce doar cantitatea de apă.'),
    ('Merită drona sau un prestator pentru erbicidat?', 'Sub câteva sute de hectare tratate pe an, prestatorul iese aproape mereu mai ieftin. Peste prag, drona proprie câștigă. Pune ofertele primite în calculatorul de cost pe hectar ca să vezi pragul pentru ferma ta.'),
]
PAGES.append({
    'slug': 'drona-pentru-erbicidat',
    'date': '2026-12-03',
    'date_ro': '3 decembrie 2026',
    'title': 'Dronă pentru erbicidat: cost, randament și legalitate',
    'kind': 'article',
    'short': 'Dronă pentru erbicidat',
    'desc': 'Drona pentru erbicidat în 2026: cât lichid folosește la hectar, randament față de erbicidator, erbicidare localizată, ce e legal în România și ce model alegi.',
    'h1': 'Dronă pentru erbicidat: ce poate, cât costă și ce e legal în 2026',
    'lead': 'Volum mic de soluție, fără urme în lan și erbicid doar unde sunt buruieni. Dar și derivă, etichete și o lege încă nevotată.',
    'body': _ERB_BODY + '\n' + _lead_box('erbicidat cu drona', 'drona-pentru-erbicidat'),
    'faq': _ERB_FAQ,
})

_CALC_ADD = """
<section class="sec"><h2>Ce intră în fiecare cost</h2>
<ul><li><strong>Dronă proprie:</strong> prețul pachetului împărțit la anii de amortizare, plus costul de operare pe hectar (energie, piese de uzură, operator). Calculatorul împarte totul la hectarele tratate pe an, adică suprafața înmulțită cu numărul de tratamente.</li>
<li><strong>Prestator cu dronă:</strong> prețul pe hectar din oferta primită, înmulțit cu hectarele tratate. Nu ai investiție, dar depinzi de calendarul prestatorului.</li>
<li><strong>Tractor și erbicidator:</strong> costul tău pe hectar, cu motorină, uzură și om. Dacă ai deja utilajele, pune doar costul variabil.</li></ul>
<p>Valorile completate din start (pachet de 250.000 lei, 25 lei/ha operare, 80 lei/ha prestator, 110 lei/ha tractor) sunt ipoteze de lucru, nu prețuri de piață. Înlocuiește-le cu ofertele tale.</p></section>

<section class="sec"><h2>Trei exemple calculate</h2>
<p>Cu valorile de pornire din calculator și 4 tratamente pe an:</p>
<div class="tw"><table class="t"><tr><th>Fermă</th><th>Hectare tratate/an</th><th>Dronă proprie</th><th>Prestator</th><th>Tractor</th><th>Zile de lucru cu drona</th></tr>
<tr><td>100 ha</td><td>400</td><td>150 lei/ha</td><td>80 lei/ha</td><td>110 lei/ha</td><td>~6</td></tr>
<tr><td>300 ha</td><td>1.200</td><td>67 lei/ha</td><td>80 lei/ha</td><td>110 lei/ha</td><td>~17</td></tr>
<tr><td>1.000 ha</td><td>4.000</td><td>38 lei/ha</td><td>80 lei/ha</td><td>110 lei/ha</td><td>~56</td></tr></table></div>
<p>Pragul de rentabilitate față de prestator iese la circa <strong>910 hectare tratate pe an</strong>: amortizarea anuală (50.000 lei) împărțită la diferența dintre prețul prestatorului și costul tău de operare (80 − 25 = 55 lei/ha). La 100 ha cu 4 tratamente, prestatorul e de departe mai ieftin; la 300 ha, drona proprie începe să câștige.</p>
<p>Atenție la ultima coloană: la 1.000 ha cu 4 tratamente, o singură dronă are nevoie de aproape 56 de zile de zbor efectiv pe an. Ferestrele de tratament sunt scurte, așa că la suprafețe mari îți trebuie două drone sau un prestator pentru vârfuri.</p></section>

<section class="sec"><h2>Când iese greșit calculul</h2>
<ul><li><strong>Productivitatea reală e mai mică decât cea din broșură.</strong> Producătorii dau ha/oră pe teren drept; cu realimentări, schimburi de baterii și parcele neregulate, pune o valoare prudentă.</li>
<li><strong>Bateriile se uzează.</strong> Un set de baterii nu ține toată durata de amortizare; include înlocuirea lor în costul de operare.</li>
<li><strong>Prestări pentru vecini.</strong> Dacă vinzi servicii, crești hectarele tratate pe an și scazi costul pe hectar. Pune-le în suprafață.</li>
<li><strong>Legalitatea.</strong> Calculul presupune că poți face tratamentele. Vezi <a href="/legislatie-drone-agricole-2026.html">situația legală la zi</a> înainte să cumperi.</li></ul></section>

<section class="sec"><h2>Cum obții cifrele tale</h2>
<p>Cele mai importante două cifre sunt prețul pachetului și prețul prestatorului din zona ta. Prețurile orientative pe modele sunt în <a href="/cat-costa-o-drona-agricola.html">cât costă o dronă agricolă</a>, iar dacă vrei oferte reale, completează formularul de mai jos: te punem în legătură cu dealeri și prestatori din județul tău. Pentru erbicidat în special, citește și <a href="/drona-pentru-erbicidat.html">ghidul dronei pentru erbicidat</a>.</p></section>
"""
_CALC_FAQ = [
    ('De la câte hectare merită o dronă agricolă proprie?', 'Cu valorile de pornire din calculator (pachet de 250.000 lei amortizat în 5 ani, 25 lei/ha operare, prestator la 80 lei/ha), de la circa 910 hectare tratate pe an, de exemplu 230 ha cu 4 tratamente. Cu ofertele tale, pragul poate fi mai jos sau mai sus.'),
    ('Cât costă stropitul cu drona la hectar?', 'Pentru o dronă proprie, costul pe hectar scade cu suprafața: în exemplul nostru, de la 150 lei/ha la 400 ha tratate pe an la 38 lei/ha la 4.000 ha. Prețul unui prestator îl afli doar din oferte, pentru că diferă mult între zone.'),
    ('Câte hectare face o dronă pe zi?', 'Depinde de model și de teren. Cu 12 ha/oră efectiv și 6 ore de zbor pe zi, ies circa 72 ha pe zi. Producătorii indică valori mai mari, de până la ~21 ha/oră pentru Agras T50, dar pe teren drept și fără pauze.'),
]
for _p in _s.SITE['pages']:
    if _p['slug'] == 'calculator-cost-hectar' and '_calc_add_v1' not in _p:
        _b = _p['body']
        _i = _b.find('<div class="box info" id="oferta"')
        _p['body'] = (_b[:_i] + _CALC_ADD + '\n' + _b[_i:]) if _i >= 0 else (_b + _CALC_ADD)
        _qs = [q for q, a in _p.get('faq', [])]
        _p['faq'] = list(_p.get('faq', [])) + [x for x in _CALC_FAQ if x[0] not in _qs]
        _p['modified'] = '2026-12-03'
        _p['date_ro'] = '3 decembrie 2026'
        _p['_calc_add_v1'] = True


# --- 4 dic 2026: portada escaparate (build.py showcase) cu 3 drone
_SVG_D = """<svg class="xh-svg" viewBox="0 0 900 420" role="img" aria-label="Animație: o dronă agricolă stropește un lan">
<defs><linearGradient id="xfield" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f7a2a"/><stop offset="1" stop-color="#2c4a16"/></linearGradient></defs>
<circle cx="140" cy="90" r="40" fill="#f1c232" opacity=".85"/>
<path d="M0 240 L900 240 L900 420 L0 420z" fill="url(#xfield)"/>
<g stroke="#6aa84f" stroke-width="5" opacity=".8"><line x1="450" y1="240" x2="-200" y2="420"/><line x1="450" y1="240" x2="0" y2="420"/><line x1="450" y1="240" x2="200" y2="420"/><line x1="450" y1="240" x2="400" y2="420"/><line x1="450" y1="240" x2="600" y2="420"/><line x1="450" y1="240" x2="800" y2="420"/><line x1="450" y1="240" x2="1000" y2="420"/><line x1="450" y1="240" x2="1200" y2="420"/></g>
<g class="xa-dr"><g class="xa-mist" fill="#bfe3ff"><circle cx="-30" cy="40" r="3"/><circle cx="-12" cy="58" r="3"/><circle cx="8" cy="46" r="3"/><circle cx="26" cy="62" r="3"/><circle cx="-22" cy="76" r="2.5"/><circle cx="16" cy="82" r="2.5"/></g>
<line x1="-70" y1="0" x2="70" y2="0" stroke="#d9dee5" stroke-width="6"/><rect x="-30" y="-14" width="60" height="30" rx="8" fill="#e9edf2"/><rect x="-16" y="14" width="32" height="18" rx="5" fill="#9aa3ad"/>
<ellipse class="xa-rot" cx="-70" cy="-6" rx="34" ry="5" fill="#cfd5dc" opacity=".7"/><ellipse class="xa-rot" cx="70" cy="-6" rx="34" ry="5" fill="#cfd5dc" opacity=".7"/></g>
<text class="xa-cap" x="450" y="80" text-anchor="middle">~10 L de apă la hectar</text>
</svg>"""
_s.SITE['showcase'] = {
    'acc': '#3d8b25', 'glow': '#f1c232', 'hero_bg': '#22381a', 'trim': False,
    'eyebrow': 'Drone agricole 2026', 'h1': 'Stropești fără să calci lanul.',
    'sub': 'Prețuri reale, ce e legal acum și de la câte hectare merită drona ta. Fără vânzări, fără presiune.',
    'cta1': ('Vezi cele 3 drone', '#gama'), 'cta2': ('Calculează costul pe hectar', '/calculator-cost-hectar.html'),
    'svg': _SVG_D,
    'css': """.xa-dr{animation:xad 8s ease-in-out infinite}.xa-rot{animation:xar .12s linear infinite}.xa-mist{animation:xam .7s linear infinite}
.xa-cap{font:600 22px Inter,system-ui,sans-serif;fill:#e8f0dc;opacity:0;animation:xac 8s infinite}
@keyframes xad{0%{transform:translate(-120px,170px)}50%{transform:translate(1020px,170px)}50.01%{transform:translate(1020px,205px)}100%{transform:translate(-120px,205px)}}
@keyframes xar{50%{transform:scaleX(.4)}}@keyframes xam{0%{transform:translateY(0);opacity:.9}100%{transform:translateY(18px);opacity:0}}@keyframes xac{0%,10%{opacity:0}20%,85%{opacity:1}100%{opacity:0}}
.xa-rot{transform-box:fill-box;transform-origin:center}""",
    'nav': [('#galerie', 'Pe scurt'), ('#cifre', 'În cifre'), ('#gama', 'Cele 3 drone'), ('#fata-in-fata', 'Față în față'), ('#situatii', 'Ghiduri'), ('/calculator-cost-hectar.html', 'Calculator')],
    'gallery_h': 'Pe scurt.', 'gallery_p': 'Vie și livadă, fermă mare sau doar monitorizare. Glisează.',
    'gallery': [('dji-agras-t25p', '20 L.', 'Compactă: o duce și o pilotează un singur om.'),
                ('dji-agras-t50', '40 L.', 'Calul de povară al fermelor mari.'),
                ('dji-mavic-3-multispectral', '200 ha/zbor.', 'Îți arată unde e nevoie de tratament.')],
    'stats_h': 'În cifre.', 'stats_p': 'Ce face o dronă de stropit, față de tractor.',
    'stats': [('21', 'ha/oră', 'Agras T50', 'maximul declarat de producător, pe teren drept'), ('10', 'L/ha', 'apă cu drona', 'față de ~200 L/ha cu tractorul, într-un test pe grâu'),
              ('72', 'ha/zi', 'în practică', '12 ha/oră × 6 ore de zbor'), ('910', 'ha', 'tratate pe an', 'pragul de la care drona proprie bate prestatorul, în exemplul calculatorului')],
    'stats_note': 'Cifrele de productivitate sunt ale producătorului; în practică, cu realimentări și schimburi de baterii, randamentul e mai mic. Pragul de rentabilitate depinde de ofertele tale.',
    'stats_cta': ('Calculează pentru ferma ta', '/calculator-cost-hectar.html'),
    'line_h': 'Cele 3 drone.', 'line_p': 'Am păstrat doar ce merită: o dronă compactă, una pentru suprafețe mari și una pentru monitorizare.',
    'line': [('dji-agras-t25p', '20 L'), ('dji-agras-t50', '40 L'), ('dji-mavic-3-multispectral', '4 × 5 MP')],
    'cmp_h': 'Compactă sau mare?', 'cmp_p': 'Cele două Agras pe care le cer cei mai mulți fermieri, față în față.',
    'cmp': [('dji-agras-t25p', [('Rezervor stropire', '20 L'), ('Împrăștiere', '25 kg'), ('Greutate', '33 kg'), ('Pentru', 'vii, livezi, parcele mici'), ('Preț', 'de la ~10.100 €')]),
            ('dji-agras-t50', [('Rezervor stropire', '40 L'), ('Împrăștiere', '50 kg'), ('Productivitate', 'până la 21 ha/oră'), ('Pentru', 'ferme mari, prestatori'), ('Preț', 'de la ~15.500 €')])],
    'sit_h': 'Înainte să cumperi.', 'sit_p': 'Ghidurile care răspund la întrebările reale.',
    'sit': [('/drona-pentru-erbicidat.html', '🌾', 'Dronă pentru erbicidat', 'Cost, randament și ce e legal.', '#3d6b1f', '#142408'),
            ('/legislatie-drone-agricole-2026.html', '⚖️', 'Legislația 2026', 'Ce e legal acum și ce urmează.', '#1f3a5f', '#0b1622'),
            ('/atestat-pilot-drona-agricola.html', '🎓', 'Atestat de pilot', 'Ce certificate AACR îți trebuie.', '#5a4a1b', '#211b08'),
            ('/cat-costa-o-drona-agricola.html', '💶', 'Cât costă o dronă', 'Pachete, baterii, costuri ascunse.', '#3d3d45', '#121216')],
}

# --- 4 dic 2026 (3): video real în erou + fotografii DJI oficiale fără fundal (PNG transparent din kitul de presă)
_s.SITE['showcase']['video'] = {'src': '/media/drona-hero.mp4', 'poster': '/media/drona-hero.jpg', 'credit': 'Video: Pexels'}
_DJI_PNG = {'dji-agras-t25p': 'https://mnd-assets.mynewsdesk.com/image/upload/c_limit,w_1400,f_png/kj3sojgauko2zy8enddhyj',
            'dji-agras-t50': 'https://mnd-assets.mynewsdesk.com/image/upload/c_limit,w_1400,f_png/pu5ljxxgbu5210emmga7jt'}
for _x in _s.SITE['products']:
    if _x['slug'] in _DJI_PNG:
        _x['img'], _x['img_credit'], _x['img_press'] = _DJI_PNG[_x['slug']], 'Foto: DJI (material de presă)', True

# --- 17 dic 2026: 2 articole de cumpărare (Search Console: „drona agricola pret”, „drone agricole”, „drona agricultura”)
_FIN_BODY = """<p>O dronă agricolă de stropit costă de la circa 9.000–10.000 de euro fără TVA pentru un pachet compact și peste 20.000 de euro pentru modelele mari. Mulți fermieri întreabă dacă o pot lua cu bani europeni. Răspunsul scurt: <strong>da, se poate încerca, dar nu există o finanțare dedicată dronelor</strong>, iar drona trebuie să intre la una dintre categoriile de cheltuieli eligibile ale unui program AFIR.</p>
<div class="box info"><b>Pe scurt (decembrie 2026):</b> cea mai potrivită linie pentru fermele mici a fost DR-14 „Investiții în fermele de mici dimensiuni” (AFIR): până la 50.000 de euro pe proiect, maximum 85% din costurile eligibile. Sesiunea din 2026 a fost deschisă între 1 septembrie și 31 octombrie și este închisă acum. Urmărește pe afir.ro anunțul următoarei sesiuni.</div>

<h2>DR-14: finanțarea pentru fermele mici</h2>
<p>Potrivit ghidului publicat de AFIR în august 2026, intervenția DR-14 are un buget de 108 milioane de euro și acordă granturi nerambursabile de până la 50.000 de euro pe proiect. Ajutorul public acoperă cel mult 85% din costurile eligibile; restul de minimum 15% (și orice cheltuială neeligibilă) îl plătește fermierul.</p>
<div class="tw"><table class="t"><tr><th>Condiție</th><th>DR-14 (sesiunea 2026)</th></tr>
<tr><td>Valoare maximă</td><td>50.000 € / proiect</td></tr>
<tr><td>Intensitate</td><td>maximum 85% din costurile eligibile</td></tr>
<tr><td>Dimensiunea fermei</td><td>4.000–11.999 € SO (praguri mai mici pentru unele sectoare, de ex. legume: 2.300 € SO)</td></tr>
<tr><td>Cine poate depune</td><td>PFA, II, IF, SRL și alte forme juridice, cu statut de fermier verificat în baza APIA</td></tr>
<tr><td>Cheltuieli eligibile relevante</td><td>„mașini agricole specializate și echipamente noi” și soluții digitale pentru agricultură de precizie</td></tr>
<tr><td>Sesiunea 2026</td><td>1 septembrie – 31 octombrie 2026 (închisă)</td></tr></table></div>
<p class="note">Sursa: Ghidul solicitantului DR-14 publicat de AFIR (august 2026), prezentat de StartupCafe, și anunțul de sesiune AFIR. Condițiile exacte se pot schimba de la o sesiune la alta.</p>

<h2>Intră drona la cheltuieli eligibile?</h2>
<p>Ghidul DR-14 nu numește dronele explicit. Ele pot fi argumentate la două categorii: <strong>echipamente noi specializate</strong> (o dronă de stropit sau de împrăștiere) și <strong>soluții digitale pentru agricultura de precizie</strong> (o dronă multispectrală pentru hărți de vegetație și aplicare variabilă). Ce verifici înainte să o pui în proiect:</p>
<ul><li><strong>Baza de prețuri de referință AFIR.</strong> Achizițiile simple se fac pe baza ofertelor și a bazei de date cu prețuri de referință publicate de AFIR. Verifică dacă există o categorie potrivită pentru drona ta sau dacă îți trebuie oferte comparative.</li>
<li><strong>Echipament nou.</strong> Ghidul vorbește de echipamente noi, deci o dronă second-hand nu se potrivește.</li>
<li><strong>Legalitatea utilizării.</strong> Tratamentele fitosanitare cu drona nu au încă un cadru legal clar în România. Un proiect care se bazează doar pe stropit poate primi întrebări la evaluare. O dronă care face și monitorizare sau împrăștiere de îngrășăminte e mai ușor de justificat. Vezi <a href="/legislatie-drone-agricole-2026.html">situația legală</a>.</li>
<li><strong>Consultantul.</strong> Cere-i unui consultant AFIR să confirme în scris că drona e eligibilă la sesiunea în care depui, înainte să plătești avansuri.</li></ul>

<h2>Exemplu de calcul</h2>
<p>Un pachet DJI Agras T25P cu 2 baterii era oferit în octombrie 2026 de un dealer la 9.138 € fără TVA (după o reducere de 1.000 €). Cu un grant de 85%, partea ta ar fi de circa 1.370 € plus TVA-ul (de regulă neeligibil pentru plătitorii de TVA). Cu un pachet T50 complet, de aproximativ 14.500 € fără TVA, contribuția proprie de 15% ar fi de aproximativ 2.180 €.</p>
<p class="note">Calcul ilustrativ: valoarea finanțată depinde de proiect, de punctaj și de prețurile de referință AFIR. Prețurile pachetelor sunt din oferta publicată de RIAGRO (12 octombrie 2026), citată de Financiarul.ro.</p>

<h2>Dacă nu prinzi o sesiune AFIR</h2>
<ul><li><strong>Leasing sau credit pentru utilaje.</strong> Dealerii DJI Agras lucrează de obicei cu firme de leasing. Cere oferta de leasing odată cu oferta de preț.</li>
<li><strong>Prestator în loc de dronă proprie.</strong> Sub câteva sute de hectare tratate pe an, un prestator iese adesea mai ieftin. Vezi <a href="/pret-stropit-cu-drona-hectar.html">cât costă stropitul cu drona la hectar</a>.</li>
<li><strong>Dronă mai mică, fără generator.</strong> Pachetul de bază T25P are cea mai mică investiție inițială.</li></ul>
<p>Compară costul pe hectar pentru ferma ta în <a href="/calculator-cost-hectar.html">calculatorul dronă vs prestator vs tractor</a> și vezi toate prețurile în ghidul <a href="/cat-costa-o-drona-agricola.html">cât costă o dronă agricolă</a>.</p>"""

_FIN_FAQ = [
    ('Pot cumpăra o dronă agricolă cu fonduri AFIR?',
     'Se poate încerca prin programele care finanțează echipamente agricole noi, de exemplu DR-14 pentru fermele mici (până la 50.000 € și maximum 85% din costurile eligibile). Nu există însă o finanțare dedicată dronelor, așa că eligibilitatea trebuie confirmată pentru fiecare sesiune.'),
    ('Când se deschide următoarea sesiune DR-14?',
     'Sesiunea din 2026 a fost deschisă între 1 septembrie și 31 octombrie 2026. Data următoarei sesiuni o anunță AFIR pe afir.ro.'),
    ('Se finanțează o dronă second-hand?',
     'Ghidul DR-14 se referă la echipamente noi, deci o dronă second-hand nu se încadrează la această cheltuială.'),
    ('Cât plătesc eu dacă primesc finanțare de 85%?',
     'Plătești cel puțin 15% din costurile eligibile plus cheltuielile neeligibile. La un pachet de circa 9.100 € fără TVA, partea ta ar fi de aproximativ 1.370 €, plus TVA dacă acesta nu e eligibil pentru tine.'),
]

_PRET_BODY = """<p>Nu ai nevoie de o dronă proprie ca să-ți stropești cultura cu drona. Mulți fermieri lucrează cu un prestator care vine cu drona, operatorul și bateriile și facturează la hectar. Iată cât costă în 2026 și când începe să merite o dronă proprie.</p>
<div class="box info"><b>Pe scurt:</b> o misiune agricolă cu drona costă în jur de <b>100–150 lei/ha</b> (Transilvania Business, noiembrie 2026). La suprafețe foarte mari prețul poate coborî: un prestator citat de Revista Ferma ajungea până la 65 lei/ha peste 1.000 de hectare.</div>

<h2>Prețuri orientative 2026</h2>
<div class="tw"><table class="t"><tr><th>Situație</th><th>Preț orientativ</th><th>Sursă</th></tr>
<tr><td>Misiune agricolă obișnuită</td><td>100–150 lei/ha</td><td>Transilvania Business, nov. 2026</td></tr>
<tr><td>Contracte pe suprafețe medii</td><td>85–150 lei/ha</td><td>Revista Ferma</td></tr>
<tr><td>Peste 1.000 ha contractate</td><td>de la ~65 lei/ha</td><td>Revista Ferma</td></tr></table></div>
<p class="note">Prețurile depind de distanța până la fermă, forma parcelelor, cultură, volumul de soluție și numărul de treceri. Produsul fitosanitar se plătește separat.</p>

<h2>Ce intră în preț</h2>
<ul><li><strong>Drona, bateriile și generatorul</strong> prestatorului.</li>
<li><strong>Operatorul</strong> cu atestatul de pilot. Vezi <a href="/atestat-pilot-drona-agricola.html">ce certificate trebuie să aibă</a>.</li>
<li><strong>Planificarea zborului</strong> pe conturul parcelei.</li>
<li>De regulă <strong>nu intră</strong>: produsul fitosanitar, apa și deplasările lungi. Întreabă din start.</li></ul>

<h2>Cât de repede lucrează</h2>
<p>Drona lucrează cu volum mic de soluție, de obicei 10–15 L/ha față de sute de litri cu erbicidatorul, deci se oprește rar pentru realimentare. Un prestator citat de Revista Ferma a lucrat 90 de hectare în 10 ore cu o dronă mai veche, cu lățime de lucru de 6,5 m. Una nouă, cu 9 m, poate face teoretic până la 160 de hectare în 10 ore.</p>

<h2>Prestator sau dronă proprie?</h2>
<p>Un pachet DJI Agras T25P cu 2 baterii costa în octombrie 2026 circa 9.100 € fără TVA, adică aproximativ 46.000 de lei. La 125 lei/ha plătiți unui prestator, prețul dronei acoperă cam 370 de hectare-tratament, fără să socotești operatorul, bateriile de schimb și reparațiile.</p>
<ul><li><strong>Sub câteva sute de ha-tratament pe an:</strong> prestatorul e de obicei mai avantajos.</li>
<li><strong>Peste ~1.000 ha-tratament pe an</strong> sau dacă vrei să oferi și tu servicii: drona proprie se amortizează în câțiva ani.</li>
<li>Între cele două praguri contează cifrele tale. Pune-le în <a href="/calculator-cost-hectar.html">calculatorul de cost pe hectar</a>.</li></ul>

<h2>Ce verifici la un prestator</h2>
<ul><li>Are <strong>autorizație de operare AACR</strong> pentru tipul de lucrare și <strong>asigurare de răspundere civilă</strong>.</li>
<li>Produsul pe care vrei să-l aplici are pe etichetă indicații pentru aplicarea cu volum mic sau cu drona. Cere confirmarea Oficiului Fitosanitar Județean. Tratamentele fitosanitare cu drona nu au încă un cadru legal clar în România: vezi <a href="/legislatie-drone-agricole-2026.html">ce e legal acum</a>.</li>
<li>Îți dă <strong>raportul zborului</strong> (hartă, suprafață, volum aplicat), util la controale și la evidența tratamentelor.</li></ul>
<p>Dacă vrei să cumperi totuși, vezi <a href="/cat-costa-o-drona-agricola.html">prețurile dronelor</a> și <a href="/finantare-drona-agricola.html">ce finanțări există</a>.</p>"""

_PRET_FAQ = [
    ('Cât costă stropitul cu drona la hectar?',
     'În 2026, o misiune agricolă cu drona costă în jur de 100–150 lei/ha. La contracte mari, de peste 1.000 de hectare, prețul poate coborî spre 65 lei/ha. Produsul fitosanitar se plătește separat.'),
    ('Câte hectare stropește o dronă pe zi?',
     'Depinde de dronă și de teren. Un prestator a lucrat 90 de hectare în 10 ore cu o dronă cu 6,5 m lățime de lucru; modelele noi, cu 9 m, pot face teoretic până la 160 de hectare în 10 ore.'),
    ('Când merită să-mi cumpăr dronă în loc de prestator?',
     'De regulă abia de la câteva sute până la peste o mie de hectare-tratament pe an. Sub acest prag, prestatorul iese de obicei mai ieftin. Calculul exact îl faci cu calculatorul de cost pe hectar.'),
]

PAGES.append({
    'slug': 'finantare-drona-agricola',
    'date': '2026-12-17',
    'date_ro': '17 decembrie 2026',
    'title': 'Finanțare dronă agricolă 2026: AFIR DR-14 și alternative',
    'kind': 'article',
    'short': 'Finanțare dronă agricolă',
    'desc': 'Poți lua o dronă agricolă cu bani AFIR? DR-14 pentru ferme mici: până la 50.000 €, 85% din costuri, ce e eligibil, ce verifici și un calcul pe DJI Agras T25P și T50.',
    'h1': 'Finanțare pentru drona agricolă: ce poți obține de la AFIR',
    'lead': 'Ce program se potrivește, cât acoperă, dacă drona e eligibilă și cât plătești tu din buzunar.',
    'body': _FIN_BODY + '\n' + _lead_box('o dronă agricolă', 'finantare-drona-agricola'),
    'faq': _FIN_FAQ,
})
PAGES.append({
    'slug': 'pret-stropit-cu-drona-hectar',
    'date': '2026-12-17',
    'date_ro': '17 decembrie 2026',
    'title': 'Preț stropit cu drona la hectar în 2026 (prestator)',
    'kind': 'article',
    'short': 'Preț stropit cu drona',
    'desc': 'Cât costă stropitul cu drona la hectar în 2026: 100–150 lei/ha la prestator, de la ~65 lei/ha pe suprafețe mari. Ce intră în preț și când merită drona proprie.',
    'h1': 'Cât costă stropitul cu drona la hectar în 2026',
    'lead': 'Prețuri reale de la prestatori, ce include tariful și de la câte hectare merită să-ți cumperi drona ta.',
    'body': _PRET_BODY + '\n' + _lead_box('stropit cu drona (prestator)', 'pret-stropit-cu-drona-hectar'),
    'faq': _PRET_FAQ,
})
_s.SITE['showcase']['sit'] = [('/pret-stropit-cu-drona-hectar.html', '💰', 'Preț la hectar', 'Cât cere un prestator în 2026.', '#3d6b1f', '#142408'),
                              ('/finantare-drona-agricola.html', '🇪🇺', 'Finanțare AFIR', 'Până la 50.000 €, 85% din cost.', '#1f3a5f', '#0b1622')] + _s.SITE['showcase']['sit'][:2]

# --- 19 dic 2026: 2 pagini noi pe căutări exacte: drone profesionale agricultura + închiriere dronă agricolă
_PROF_BODY = """<p>Când cauți „drone profesionale pentru agricultură” găsești de toate: de la drone mici cu cameră, bune pentru filmări, până la utilaje de 50 de kilograme care stropesc zeci de hectare pe oră. Aici vezi ce înseamnă de fapt o dronă agricolă profesională, ce tipuri există și cât costă în 2026.</p>
<div class="box info"><b>Pe scurt:</b> o dronă agricolă profesională are rezervor de 20–100 L, navigație RTK cu precizie de centimetri, zbor automat pe traseu și senzori de evitare a obstacolelor. Un pachet complet pornește de la circa 10.100 € (DJI Agras T25P) și trece de 15.500 € la modelele de 40 L. Pentru monitorizare, o dronă multispectrală costă în jur de 4.500 €.</div>

<h2>Ce face o dronă „profesională”</h2>
<ul><li><strong>Sarcină utilă reală.</strong> Rezervor de 20–100 L pentru stropit și 30–150 L pentru împrăștiat granule (îngrășăminte, semințe).</li>
<li><strong>Zbor automat.</strong> Desenezi parcela pe telecomandă sau o încarci dintr-o hartă, iar drona zboară singură pe benzi paralele, cu suprapunere controlată.</li>
<li><strong>Poziționare RTK.</strong> Precizie de ordinul centimetrilor, deci nu sare benzi și nu stropește de două ori aceeași zonă.</li>
<li><strong>Siguranță.</strong> Radar și camere pentru obstacole (stâlpi, copaci, fire), urmărirea terenului pe pante.</li>
<li><strong>Rezistență.</strong> Construită să fie spălată după tratamente și să zboare zilnic, sezon de sezon.</li></ul>
<p>O dronă de consum cu cameră (de tip DJI Mini sau Mavic obișnuit) poate face poze frumoase lanului, dar nu poate stropi și nu dă hărți de vegetație utilizabile agronomic.</p>

<h2>Cele trei tipuri de drone profesionale agricole</h2>
<div class="tw"><table class="t"><tr><th>Tip</th><th>Ce face</th><th>Modele</th><th>Preț orientativ</th></tr>
<tr><td>Stropit și împrăștiere, compacte</td><td>Tratamente pe parcele mici, vii, livezi; împrăștiere 25 kg</td><td><a href="/dji-agras-t25p.html">DJI Agras T25P</a></td><td>de la ~10.100 €</td></tr>
<tr><td>Stropit și împrăștiere, mari</td><td>Culturi de câmp, prestatori; rezervor 40–100 L</td><td><a href="/dji-agras-t50.html">Agras T50</a>, <a href="/dji-agras-t55.html">T55</a>, <a href="/dji-agras-t70p.html">T70P</a>, <a href="/dji-agras-t100.html">T100</a>, <a href="/xag-p150-max.html">XAG P150 Max</a></td><td>T50 de la ~15.500 €; restul la cerere</td></tr>
<tr><td>Cartografiere și monitorizare</td><td>Hărți NDVI, numărare plante, zone cu stres hidric, hărți pentru aplicare variabilă</td><td><a href="/dji-mavic-3-multispectral.html">DJI Mavic 3 Multispectral</a></td><td>~4.500 €</td></tr></table></div>
<p class="note">Prețuri orientative din ofertele dealerilor, fără TVA. Pachetele diferă prin numărul de baterii, încărcător sau generator. Toate cifrele, în ghidul <a href="/cat-costa-o-drona-agricola.html">cât costă o dronă agricolă</a>.</p>

<h2>Comparație rapidă: dronele de stropit</h2>
<div class="tw"><table class="t"><tr><th>Model</th><th>Rezervor stropire</th><th>Lățime de lucru</th><th>Rezervor împrăștiere</th><th>Potrivit pentru</th></tr>
<tr><td>Agras T25P</td><td>20 L</td><td>4–7 m</td><td>30 L</td><td>vii, livezi, parcele mici</td></tr>
<tr><td>Agras T50</td><td>40 L</td><td>4–11 m</td><td>75 L</td><td>culturi mari, prestatori</td></tr>
<tr><td>Agras T55</td><td>50 L</td><td>4–11 m</td><td>80 L</td><td>ferme medii și mari</td></tr>
<tr><td>Agras T70P</td><td>70 L</td><td>—</td><td>100 L</td><td>prestatori, peste 1.000 ha/an</td></tr>
<tr><td>Agras T100</td><td>100 L</td><td>5–13 m</td><td>150 L</td><td>ferme foarte mari, flote</td></tr>
<tr><td>XAG P150 Max</td><td>80 L</td><td>5–10 m</td><td>115 L</td><td>alternativă la DJI</td></tr></table></div>
<p>Toate specificațiile, față în față, sunt în <a href="/dji-agras-comparatie.html">comparația DJI Agras</a>.</p>

<h2>Ce îți mai trebuie în afară de dronă</h2>
<ul><li><strong>Baterii de schimb și încărcare rapidă.</strong> O baterie ține un singur zbor de lucru, așa că la stropit se lucrează prin rotație, cu 2–3 baterii și un încărcător sau un generator la marginea câmpului.</li>
<li><strong>Atestat de pilot.</strong> Dronele de stropit zboară în categoria „specifică”, cu certificat AACR. Vezi <a href="/atestat-pilot-drona-agricola.html">ce atestat îți trebuie</a>.</li>
<li><strong>Asigurare de răspundere civilă</strong> pentru operare.</li>
<li><strong>Situația legală a tratamentelor.</strong> Stropitul cu drona nu are încă un cadru legal clar în România; vezi <a href="/legislatie-drone-agricole-2026.html">ce e legal acum</a>.</li></ul>

<h2>Cumpărare, prestator sau finanțare</h2>
<p>Pentru o fermă care tratează câteva sute de hectare pe an, un prestator iese de obicei mai ieftin: <a href="/pret-stropit-cu-drona-hectar.html">100–150 lei/ha în 2026</a>. Drona proprie începe să merite peste ~1.000 de hectare-tratament pe an sau dacă vrei să oferi și tu servicii. Calculul pentru ferma ta îl faci în <a href="/calculator-cost-hectar.html">calculatorul de cost pe hectar</a>, iar dacă vrei să cumperi, vezi ce <a href="/finantare-drona-agricola.html">finanțări AFIR</a> există.</p>"""

_PROF_FAQ = [
    ('Ce dronă profesională e potrivită pentru o fermă mică?',
     'Pentru parcele mici, vii și livezi, un model compact cu rezervor de 20 L, cum e DJI Agras T25P, de la circa 10.100 € pachetul. Sub câteva sute de hectare tratate pe an, merită comparat și cu un prestator.'),
    ('Cât costă o dronă agricolă profesională?',
     'În 2026, de la circa 10.100 € pentru un pachet DJI Agras T25P și de la circa 15.500 € pentru Agras T50. Modelele mari (T70P, T100, XAG P150 Max) au preț la cerere. O dronă multispectrală pentru monitorizare costă în jur de 4.500 €.'),
    ('Pot folosi o dronă obișnuită cu cameră în agricultură?',
     'Doar pentru inspecții vizuale. Pentru hărți de vegetație ai nevoie de o dronă multispectrală, iar pentru tratamente de o dronă de stropit cu rezervor și zbor automat.'),
    ('Am nevoie de atestat pentru o dronă agricolă profesională?',
     'Da. Dronele de stropit se operează în categoria specifică, cu certificat de pilot AACR și autorizație de operare. Detaliile sunt în ghidul despre atestatul de pilot.'),
]

_INCH_BODY = """<p>Mulți fermieri caută „închiriere dronă agricolă” pentru că nu vor să plătească 10.000–15.000 € pe o dronă folosită câteva zile pe an. În practică, aproape întotdeauna nu închiriezi drona singură, ci serviciul: un prestator vine cu drona, operatorul și bateriile și facturează la hectar.</p>
<div class="box info"><b>Pe scurt:</b> în 2026 un prestator cere în jur de <b>100–150 lei/ha</b> pentru o misiune cu drona; la suprafețe foarte mari, prețul poate coborî spre 65 lei/ha. Închirierea dronei fără operator e rară, pentru că pilotarea cere atestat AACR, iar o dronă de 40–50 kg nu e un echipament pe care firmele îl dau ușor din mână.</div>

<h2>Cele trei variante reale</h2>
<div class="tw"><table class="t"><tr><th>Variantă</th><th>Cum funcționează</th><th>Cost</th><th>Pentru cine</th></tr>
<tr><td>Prestator (dronă + operator)</td><td>Plătești la hectar, prestatorul face tot</td><td>~100–150 lei/ha, produsul separat</td><td>majoritatea fermelor</td></tr>
<tr><td>Dronă fără operator</td><td>Închiriezi echipamentul și zbori tu</td><td>la ofertă, rar disponibil</td><td>doar dacă ai atestat și autorizație de operare</td></tr>
<tr><td>Leasing pe dronă proprie</td><td>Plătești rate lunare și ai drona tot timpul</td><td>pachet de la ~10.100 € (T25P)</td><td>ferme mari sau viitori prestatori</td></tr></table></div>
<p class="note">Tarife de prestator: Transilvania Business (noiembrie 2026) și Revista Ferma. Detalii în <a href="/pret-stropit-cu-drona-hectar.html">prețul stropitului cu drona la hectar</a>.</p>

<h2>De ce nu se închiriază drona „goală”</h2>
<ul><li><strong>Atestatul.</strong> Dronele de stropit se pilotează în categoria „specifică”, cu certificat AACR și autorizație de operare. Fără ele, zborul nu e legal. Vezi <a href="/atestat-pilot-drona-agricola.html">ce atestat îți trebuie</a>.</li>
<li><strong>Riscul de avarie.</strong> O aterizare greșită sau un fir electric ratat costă mii de euro. Puține firme își asumă asta fără operatorul lor.</li>
<li><strong>Logistica.</strong> Drona nu lucrează singură: are nevoie de 2–3 baterii prin rotație, încărcător sau generator și cineva care prepară soluția.</li></ul>

<h2>Ce să ceri în oferta prestatorului</h2>
<ol><li><strong>Prețul pe hectar</strong> și ce include: deplasarea, apa, numărul de treceri.</li>
<li><strong>Autorizația AACR</strong> și <strong>asigurarea de răspundere civilă</strong>.</li>
<li><strong>Volumul de soluție la hectar</strong> și mărimea picăturilor pentru produsul tău.</li>
<li><strong>Raportul zborului</strong> (hartă, suprafață, volum aplicat), util la evidența tratamentelor.</li>
<li><strong>Disponibilitatea în fereastra de tratament.</strong> În vârf de sezon prestatorii sunt aglomerați; rezervă din timp.</li></ol>
<p>Tratamentele fitosanitare cu drona nu au încă un cadru legal clar în România. Cere confirmarea Oficiului Fitosanitar Județean și verifică eticheta produsului. Vezi <a href="/legislatie-drone-agricole-2026.html">ce e legal acum</a>.</p>

<h2>Când merită să cumperi în loc să închiriezi</h2>
<p>Un pachet DJI Agras T25P costa în octombrie 2026 circa 9.100 € fără TVA (după reducere), adică aproximativ 46.000 de lei. La 125 lei/ha plătiți unui prestator, prețul dronei acoperă cam 370 de hectare-tratament, fără operator, baterii de schimb și reparații. De aceea drona proprie începe să merite abia de la câteva sute până la peste o mie de hectare-tratament pe an. Pune cifrele tale în <a href="/calculator-cost-hectar.html">calculatorul de cost pe hectar</a> și vezi ce <a href="/finantare-drona-agricola.html">finanțare</a> poți obține dacă vrei să cumperi.</p>"""

_INCH_FAQ = [
    ('Cât costă închirierea unei drone agricole?',
     'Cel mai des plătești serviciul, nu drona: în 2026, în jur de 100–150 lei/ha pentru o misiune cu drona, cu operator inclus. La contracte de peste 1.000 de hectare, prețul poate coborî spre 65 lei/ha. Produsul fitosanitar se plătește separat.'),
    ('Pot închiria o dronă agricolă fără operator?',
     'Rar. Pilotarea unei drone de stropit cere certificat AACR și autorizație de operare, iar riscul de avarie e mare, așa că majoritatea firmelor oferă doar serviciul cu operatorul lor.'),
    ('Ce e mai avantajos: închiriere sau dronă proprie?',
     'Sub câteva sute de hectare-tratament pe an, prestatorul iese de obicei mai ieftin. Drona proprie merită de la câteva sute până la peste o mie de hectare-tratament pe an sau dacă vrei să faci și prestări de servicii.'),
]

PAGES.append({
    'slug': 'drone-profesionale-agricultura',
    'date': '2026-12-19',
    'date_ro': '19 decembrie 2026',
    'title': 'Drone profesionale pentru agricultură 2026: tipuri și prețuri',
    'kind': 'article',
    'short': 'Drone profesionale agricultură',
    'desc': 'Ce înseamnă o dronă agricolă profesională: stropit, împrăștiere și cartografiere. Modele DJI Agras și XAG, specificații și prețuri 2026, de la ~10.100 €.',
    'h1': 'Drone profesionale pentru agricultură: ce tipuri există și cât costă',
    'lead': 'Diferența dintre o dronă cu cameră și un utilaj agricol care zboară, cele trei tipuri de drone profesionale și prețurile din 2026.',
    'body': _PROF_BODY + '\n' + _lead_box('o dronă agricolă profesională', 'drone-profesionale-agricultura'),
    'faq': _PROF_FAQ,
})
PAGES.append({
    'slug': 'inchiriere-drona-agricola',
    'date': '2026-12-19',
    'date_ro': '19 decembrie 2026',
    'title': 'Închiriere dronă agricolă 2026: preț la hectar și variante',
    'kind': 'article',
    'short': 'Închiriere dronă agricolă',
    'desc': 'Închiriere dronă agricolă în 2026: prestator cu operator de la ~100–150 lei/ha, de ce drona fără operator e rară, ce ceri în ofertă și când merită să cumperi.',
    'h1': 'Închiriere dronă agricolă: cât costă și ce variante ai în 2026',
    'lead': 'De ce aproape mereu închiriezi serviciul, nu drona, cât costă la hectar și de la câte hectare merită să cumperi.',
    'body': _INCH_BODY + '\n' + _lead_box('închiriere dronă / prestator', 'inchiriere-drona-agricola'),
    'faq': _INCH_FAQ,
})
_s.SITE['showcase']['sit'] = [('/drone-profesionale-agricultura.html', '🚁', 'Drone profesionale', 'Tipuri, modele și prețuri 2026.', '#3d6b1f', '#142408'),
                              ('/inchiriere-drona-agricola.html', '🤝', 'Închiriere dronă', 'Prestator de la ~100 lei/ha.', '#1f3a5f', '#0b1622')] + _s.SITE['showcase']['sit'][:2]

# --- 27 dic 2026: întărire pagină „drona agricola pret” (H1 exact, prețuri în lei, FAQ)
_PRET_LEI = """<h2>Drona agricolă preț în lei (orientativ)</h2>
<div class="tw"><table class="t"><tr><th>Model</th><th>Preț în euro</th><th>Aprox. în lei</th></tr>
<tr><td><a href="/dji-agras-t25p.html">DJI Agras T25P</a></td><td>de la ~10.100 €</td><td>~51.000 lei</td></tr>
<tr><td><a href="/dji-agras-t50.html">DJI Agras T50</a></td><td>de la ~15.500 €</td><td>~79.000 lei</td></tr>
<tr><td><a href="/dji-mavic-3-multispectral.html">DJI Mavic 3 Multispectral</a></td><td>~4.500 €</td><td>~23.000 lei</td></tr>
<tr><td>Pachete mari (T100 cu generator și RTK)</td><td>spre ~60.000 €</td><td>~305.000 lei</td></tr></table></div>
<p class="note">Conversie la aproximativ 5,1 lei/euro, rotunjită. Dealerii facturează de obicei în euro sau la cursul zilei; cere oferta cu TVA inclus. Pentru tipurile de drone și ce face fiecare, vezi <a href="/drone-profesionale-agricultura.html">drone profesionale pentru agricultură</a>; dacă vrei doar serviciul, vezi <a href="/inchiriere-drona-agricola.html">închirierea cu operator</a>.</p>
"""
_PRET_FAQ_ADD = [
    ('Cât costă o dronă agricolă în lei?',
     'Orientativ, de la circa 51.000 de lei pentru un pachet DJI Agras T25P (~10.100 €) și circa 79.000 de lei pentru Agras T50 (~15.500 €), la un curs de aproximativ 5,1 lei/euro. Pachetele mari pot trece de 300.000 de lei.'),
    ('Care e cea mai ieftină dronă agricolă de stropit?',
     'Dintre modelele noi vândute în România, DJI Agras T25P este cea mai accesibilă dronă de stropit, cu pachete de la circa 10.100 €. Mai ieftin decât atât găsești doar drone second-hand sau serviciul unui prestator, de la circa 100 lei/ha.'),
]
for _p in _s.SITE['pages']:
    if _p['slug'] == 'cat-costa-o-drona-agricola':
        _p['h1'] = 'Drona agricolă preț 2026: cât costă fiecare model'
        _p['body'] = _p['body'].replace('<h2>Ce primești într-un pachet complet</h2>', _PRET_LEI + '\n<h2>Ce primești într-un pachet complet</h2>', 1)
        _qs = [q for q, a in _p.get('faq', [])]
        _p['faq'] = list(_p.get('faq', [])) + [x for x in _PRET_FAQ_ADD if x[0] not in _qs]
        _p['modified'] = '2026-12-27'
        _p['date_ro'] = '27 decembrie 2026'

# --- 1 ian 2027: anul 2027 în titlurile ghidurilor evergreen (datele din text rămân cu data lor)
import re as _re_y
import site_dronaagricola as _s_y
try:
    import site_dronaagricola_p as _p_y
except ImportError:
    _p_y = None
_Y_SLUGS = {'index', 'cat-costa-o-drona-agricola', 'inchiriere-drona-agricola', 'dji-agras-comparatie', 'drone-profesionale-agricultura'}
_Y_RX = _re_y.compile(r'(?<!ianuarie )(?<!februarie )(?<!martie )(?<!aprilie )(?<!mai )(?<!iunie )(?<!iulie )(?<!august )(?<!septembrie )(?<!octombrie )(?<!noiembrie )(?<!decembrie )\b2026\b')
def _y27(_d):
    for _k in ('title', 'h1', 'desc', 'lead'):
        if isinstance(_d.get(_k), str):
            _d[_k] = _Y_RX.sub('2027', _d[_k])
for _pg in list(_s_y.SITE['pages']) + list(PAGES):
    if _pg.get('slug') in _Y_SLUGS:
        _y27(_pg)
        _pg['modified'] = '2027-01-01'
if 'index' in _Y_SLUGS and _p_y is not None and isinstance(getattr(_p_y, 'CFG', None), dict):
    _y27(_p_y.CFG)
