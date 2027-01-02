import html, sys, os
OUT = sys.argv[1]
B = os.path.dirname(os.path.abspath(__file__))
E = html.escape
PIP = "Populism in Power: Discourse &amp; Performativity in SYRIZA and Donald Trump"
NAV = [("index.html", "Home"), ("books.html", "Books"), ("research.html", "Research"), ("media.html", "Media"),
       ("talks.html", "Talks"), ("teaching.html", "Teaching"), ("populism-specialist-group.html", "Populism Specialist Group"), ("cv.html", "CV")]

def page(fname, title, search, main):
    cur = "books.html" if fname in ("populism-in-power.html", "governmentalities-of-crisis.html") else fname
    nav = "\n".join(f'      <a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in NAV)
    full = "Giorgos Venizelos" if fname == "index.html" else f"{title} | Giorgos Venizelos"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full}</title>
<meta name="claude:search" content="{E(search)}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html">Giorgos Venizelos</a>
    <nav class="nav" aria-label="Main">
{nav}
    </nav>
  </div>
</header>
{main}
<footer class="site-foot">
  <div class="wrap">
    <span>© Giorgos Venizelos</span>
    <span><a href="contact.html">Contact</a></span>
  </div>
</footer>
</body>
</html>
'''

def head(h1, intro=""):
    return f'<section class="band page-head"><div class="wrap"><h1>{h1}</h1>{f"<p class=\"intro-text\">{intro}</p>" if intro else ""}</div></section>'

def ph(label):
    return f'<div class="ph"><span>{label}</span></div>'

# ---------------- MEDIA ----------------
def lang_line(en=None, gr=None):
    if en and gr:
        return f'<p class="langs">Read in: <a href="{en}">English</a> | <a href="{gr}" lang="el">Ελληνικά</a> <span>(full version)</span></p>'
    if gr:
        return f'<p class="langs">Read in: <a href="{gr}" lang="el">Ελληνικά</a></p>'
    return ""

def mcard(title, href, source, desc, img=None, imglabel="", en=None, gr=None, extra="", lang=None, video=None, logo=None):
    thumb = f'<img src="img/{img}" alt="" loading="lazy">' if img else ph(imglabel)
    la = f' lang="{lang}"' if lang else ""
    if video:
        left = f'<div class="thumb vid"><iframe src="https://www.youtube-nocookie.com/embed/{video}" title="{E(title)}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>'
        extra = f'<p class="langs"><a href="https://www.youtube.com/watch?v={video}">Watch on YouTube</a></p>' + extra
    else:
        if logo:
            dk = f'<img class="dk" src="img/{logo[2]}" alt="">' if len(logo)>2 else ""
            left = f'<a class="thumb lg{" duo" if dk else ""}" href="{href}" tabindex="-1" aria-hidden="true" style="background:{"var(--bg)" if logo[1] in ("#ffffff","#fff") else logo[1]}"><img src="img/{logo[0]}" alt="">{dk}</a>'
        else:
            left = f'<a class="thumb" href="{href}" tabindex="-1" aria-hidden="true">{thumb}</a>'
    cls = "mcard v" if video else "mcard"
    return f'''<article class="{cls}">
  {left}
  <div class="mbody">
    <h3{la}><a href="{href}">{title}</a></h3>
    <p class="source">{source}</p>
    <p class="desc">{desc}</p>
    {lang_line(en, gr)}{extra}
  </div>
</article>'''

def spotify(eid, t):
    return f'<iframe class="spotify" src="https://open.spotify.com/embed/episode/{eid}" width="100%" height="152" frameborder="0" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy" title="{E(t)}"></iframe><p class="langs"><a href="https://open.spotify.com/episode/{eid}">Listen on Spotify</a></p>'

PH_EN = "https://en.philenews.com/politics/giorgos-venizelos-cyprus-crisis-left-wing-politics/"
PH_GR = "https://www.philenews.com/politiki/article/1774115/kypros-kourema-politikes-synepeies-giorgos-venizelos-synentefxi/"
PHPDF = f'<p class="langs">Read in: <a href="{PH_EN}">English</a> | <a href="{PH_GR}" lang="el">Ελληνικά</a> (full version) | <a href="media/phileleftheros-2026-09-27.pdf">Print edition</a> (PDF)</p>'
GZ_EN = "https://en.philenews.com/op-eds/op-ed-disinformation-as-complicity-to-the-gaza-genocide/"
GZ_GR = "https://www.philenews.com/apopsis/paremvaseis-ston-f/article/1610257/i-parapliroforisi-os-sinenesi-ston-afanismo-tis-gazas/"
POLPDF = '<p class="langs">Read in: <a href="'+"https://www.politis.com.cy/politis-news/politiki/1034503/h-dimokratia-stin-epokhi-tis-monimis-kai-diarkous-krisis-ena-vivlio-ghia-tin-eksoysia-to-khreos-kai-tis-antistaseis"+'" lang="el">Ελληνικά</a> (online) | <a href="media/politis-2026-09-27.pdf">Print edition</a> (PDF)</p>'
POL = "https://www.politis.com.cy/politis-news/politiki/1034503/h-dimokratia-stin-epokhi-tis-monimis-kai-diarkous-krisis-ena-vivlio-ghia-tin-eksoysia-to-khreos-kai-tis-antistaseis"

podcasts = [
    mcard("Trapped in the Cycle? The Year of Elections and the Politics of (Anti-)Populism", "https://open.spotify.com/episode/4Oxi2rcNObz9IEAfEYfcy5",
          "RevDem Podcast, April 2025 · 32 min",
          "A discussion of the antagonism between populism and anti-populism: whether opposing populism protects democratic institutions or instead risks elitism, exclusion and deeper polarisation, with reference to recent developments in the United States and Germany.",
          logo=("logo-revdem.png", "transparent", "logo-revdem-dark.png"), extra=spotify("4Oxi2rcNObz9IEAfEYfcy5", "Trapped in the Cycle?")),
    mcard("Populism in Power: A Conversation with Giorgos Venizelos", "https://open.spotify.com/episode/7DTHvpqQ4xSVYDoS5NQrBR",
          "RevDem Podcast, August 2024 · 26 min",
          "A conversation on the book <em>Populism in Power</em>: how populism is defined, what distinguishes populist from non-populist actors, and why populist communication must be understood through gestures, style and aesthetics as well as rhetoric.",
          logo=("logo-revdem.png", "transparent", "logo-revdem-dark.png"), extra=spotify("7DTHvpqQ4xSVYDoS5NQrBR", "Populism in Power")),
]
writing = [
    mcard("Η ήττα του Orbán: Τέλος της αυταρχικής στροφής ή αναδιάταξη της;", "https://www.philenews.com/apopsis/paremvaseis-ston-f/article/1707352/i-itta-tou-orban-telos-tis-aftarchikis-strofis-i-anadiataxi-tis/",
          "Phileleftheros, April 2026",
          "An op-ed on the defeat of Viktor Orbán in the 2026 Hungarian election, arguing that the victory of a conservative challenger ends a long period of concentrated power but does not by itself reverse the authoritarian turn or the normalisation of far-right politics.",
          logo=("logo-philenews.svg", "#ffffff"), gr="https://www.philenews.com/apopsis/paremvaseis-ston-f/article/1707352/i-itta-tou-orban-telos-tis-aftarchikis-strofis-i-anadiataxi-tis/", lang="el"),
    mcard("Disinformation as complicity to the Gaza genocide", GZ_EN, "Phileleftheros, August 2025",
          "An op-ed on the denial of the humanitarian catastrophe in Gaza in parts of the Cypriot press, and on the accountability of columnists, media organisations and the Cyprus Media Ethics Committee.",
          img="media-2025-gaza-op-ed.jpg", en=GZ_EN, gr=GZ_GR),
    mcard("Επανεκλογή Trump κόντρα στην αλαζονεία των φιλελεύθερων ελίτ", "https://eteron.org/epaneklogi-trump-kontra-stin-alazoneia-ton-fileleytheron-elit/",
          "Eteron, November 2024", "An essay on the 2024 re-election of Donald Trump as a response to the arrogance of liberal elites.",
          img="media-eteron.jpg", gr="https://eteron.org/epaneklogi-trump-kontra-stin-alazoneia-ton-fileleytheron-elit/", lang="el"),
    mcard("La météo européenne du progrès social", "https://www.revuepolitique.be/la-meteo/", "Politique (Brussels), 2024",
          "Contributions to a quarterly map of the political trends and events that shape social progress and the left across Europe.",
          img="media-politique.jpg", lang="fr", extra='<p class="langs">Read in: <a href="https://www.revuepolitique.be/la-meteo/" lang="fr">Français</a></p>'),
    mcard("Debunking myths about populism in power", "https://theloop.ecpr.eu/debunking-myths-about-populism-in-power/", "The Loop (ECPR), May 2024",
          "An essay that challenges three common assumptions about how populist actors behave once in government.", img="media-loop.jpg"),
    mcard("Cyprus 2023 elections: politics turns rightward amid severe corruption", "https://democracyparadox.com/2023/02/02/cyprus-2023-elections-politics-turns-rightward-amid-severe-corruption/",
          "Democracy Paradox, February 2023", "An analysis of the political dynamics of the 2023 presidential election in Cyprus, set against a background of severe corruption scandals.", img="media-demparadox.jpg"),
    mcard("Left populism is down but not out", "https://jacobin.com/2020/03/left-populism-political-strategy-class-power", "Jacobin, March 2020",
          "An essay arguing that recent setbacks for left-wing parties across Europe do not mark the end of left populism as a political strategy.", img="media-jacobin-2020.jpg"),
    mcard("The elitism of the “anti-populists”", "https://jacobin.com/2019/09/the-elitism-of-the-anti-populists", "Jacobin, September 2019",
          "An essay on the elitist assumptions that underpin much of the commentary on the “populist threat”.", img="media-jacobin-2019.jpg"),
]
conversations = [
    mcard("After populism and the pandemic", "https://tribunemag.co.uk/2021/12/after-populism-and-the-pandemic", "Tribune, December 2021",
          "A conversation on the end of the populist moment of the 2010s and the prospects of the left after the pandemic.", img="media-tribune.jpg"),
    mcard("The populist hype, the people and the far right", "https://www.race.ed.ac.uk/blog/2021/populist-hype-people-and-far-right", "RACE.ED, University of Edinburgh, October 2021",
          "A conversation on the populist hype, the mainstreaming of the far right and the uses of “the people”, first published in <em>Populism</em>, issue 4.", img="media-raceed.jpg"),
]
TRUMP_PH = "https://www.philenews.com/kosmos/ekloges-ipa-2024/article/1525964/o-odostrotiras-trab-pos-erminevoun-dio-kiprii-epistimones-tin-eklogi-tou/"
OPIN = "https://www.theopinion.gr/synenteykseis/poios-einai-o-ntonalnt-tramp-stin-pragmatikotita-kai-ti-perimenoyme-apo-ayton-enas-ereynitis-apanta-sto-theopinion/"
interviews = [
    mcard("Why Cyprus never had its own SYRIZA", PH_EN, "Phileleftheros, 27 September 2026",
          "An interview on the book <em>Governmentalities of Crisis: Greece–Spain</em>, and on why the bailout and the deposit haircut in Cyprus produced no new left-wing force comparable to SYRIZA in Greece or Podemos in Spain.",
          img="media-2026-philenews-interview.jpg", extra=PHPDF),
    mcard("Η δημοκρατία στην εποχή της μόνιμης και διαρκούς κρίσης", POL, "Politis, 27 September 2026",
          "An interview with the authors of <em>Governmentalities of Crisis: Greece–Spain</em> on how austerity became a permanent mode of governance in Greece and Spain, and on the forms of democratic resistance it provoked.",
          img="media-2026-politis-interview.jpg", extra=POLPDF, lang="el"),
    mcard("Ποιος είναι ο Ντόναλντ Τραμπ στην πραγματικότητα και τι περιμένουμε από αυτόν", OPIN, "TheOpinion, January 2025",
          "An interview on the political profile of Donald Trump and the prospects of his second presidency.", img="media-theopinion.jpg", gr=OPIN, lang="el"),
    mcard("Ο οδοστρωτήρας Τραμπ: πώς ερμηνεύουν δύο Κύπριοι επιστήμονες την εκλογή του", TRUMP_PH, "Phileleftheros, November 2024",
          "An expert commentary on the interpretation of the result of the 2024 presidential election in the United States.", img="media-philenews-trump.jpg", gr=TRUMP_PH, lang="el"),
    mcard("Populism in power, and the similarities and differences of left- and right-wing populists", "https://www.illiberalism.org/giorgos-venizelos-on-populism-in-power-and-the-similarities-and-differences-of-left-and-right-wing-populists/",
          "Illiberalism Studies Program, July 2023",
          "An interview on the performative dimension of populism, how populists navigate power, and the trajectory of populism in the years ahead.", img="media-illiberalism.jpg"),
]
talks_v = [
    mcard("Populism and anti-populism in the age of fake news", "https://www.youtube.com/watch?v=X3ZPRTJGqL8", "CIES-Iscte, Lisbon (online seminar), April 2023",
          "A seminar talk on populism and anti-populism in a media environment shaped by disinformation, given in the monthly seminar series on social movements and political action.", video="X3ZPRTJGqL8"),
]
discussions_v = [
    mcard("Greece, austerity and you! Catching up on Greek politics", "https://www.youtube.com/watch?v=Mw5rCkW-heM", "Smart Club (The Committee Program), July 2021",
          "A panel discussion on Greek politics and austerity before and after SYRIZA.", video="Mw5rCkW-heM"),
]
media_main = head("Media", "Podcasts, public writing, conversations with scholars and interviews.") + f'''
<section class="band" style="padding-top:0"><div class="wrap">
<nav class="jump" aria-label="On this page"><a href="#podcasts">Podcasts</a><a href="#writing">Public writing</a><a href="#conversations">Conversations</a><a href="#interviews">Interviews</a><a href="#talks">Talks</a><a href="#discussions">Discussions</a></nav>
<h2 id="podcasts">Podcasts</h2><div class="mlist">{"".join(podcasts)}</div>
<h2 id="writing">Public writing</h2><div class="mlist">{"".join(writing)}</div>
<h2 id="conversations">Conversations</h2><div class="mlist">{"".join(conversations)}</div>
<h2 id="interviews">Interviews</h2><div class="mlist">{"".join(interviews)}</div>
<h2 id="talks">Talks</h2><div class="mlist">{"".join(talks_v)}</div>
<h2 id="discussions">Discussions</h2><div class="mlist">{"".join(discussions_v)}</div>
</div></section>'''

# ---------------- TALKS ----------------
def tcard(label, title, lines, img=None, imglabel="", links=(), lang=None):
    pic = f'<a class="poster" href="img/{img}"><img class="bg" src="img/{img}" alt="" loading="lazy" aria-hidden="true"><img class="fg" src="img/{img}" alt="Poster: {E(title)}" loading="lazy"></a>' if img else f'<div class="poster">{ph(imglabel)}</div>'
    la = f' lang="{lang}"' if lang else ""
    ls = "".join(f'<p class="when">{l}</p>' for l in lines)
    lk = "".join(f'<a class="pill" href="{h}">{t}</a>' for t, h in links)
    return f'<article class="tcard">{pic}<div class="tbody"><p class="label">{label}</p><h3{la}>{title}</h3>{ls}{f"<p class=\"pills\">{lk}</p>" if lk else ""}</div></article>'

GR = "Κυβερνολογικές της Κρίσης: Ελλάδα–Ισπανία"
talks = {
 "2026": [
  tcard("Book presentation", GR, ["Co-authored with Giorgos Dimitriou and Alexandros Kioupkiolis", "Faculty of Communication and Media Studies, Cyprus University of Technology, Limassol: 29 September 2026", "Prozak café, Nicosia: 30 September 2026", "Both in Greek"], img="talk-2026-09-limassol-nicosia.jpg", lang="el"),
  tcard("Book presentation", GR, ["Co-authored with Giorgos Dimitriou and Alexandros Kioupkiolis", "Themelio bookshop, Athens (in Greek)", "2 March 2026. Discussants: Marina Prentoulis, Aliki Kosyfologou. Chair: Gerasimos Kouzelis"], img="talk-2026-03-athens.jpg", lang="el"),
 ],
 "2024": [
  tcard("Seminar", "The anti-populist logic of pro-vax discourse", ["HEPP Seminar Series, University of Helsinki", "18 November 2024"], img="talk-2024-11-helsinki-hepp.jpg"),
  tcard("Book presentation", PIP, ["Democracy Institute, Central European University, Budapest", "18 September 2024"], img="talk-2024-09-budapest.jpg"),
  tcard("Book presentation", PIP, ["STALS seminars, Scuola Superiore Sant'Anna, Pisa (online)", "16 February 2024. Discussants: Camila Vergara, Paul Blokker"], img="talk-2024-02-pisa.jpg"),
  tcard("Book presentation", PIP, ["Hellenic Studies Program, MacMillan Center, Yale University", "25 January 2024. Discussant: Paris Aslanidis"], img="talk-2024-01-yale.jpg"),
 ],
 "2023": [
  tcard("Book presentation", PIP, ["Helsinki Hub on Emotions, Populism and Polarisation, University of Helsinki", "20 November 2023. Discussant: Emilia Palonen"], img="talk-2023-11-helsinki-hub.jpg"),
  tcard("Invited lecture", PIP, ["Sociedad Argentina de Análisis Político (SAAP), online", "21 July 2023. Discussants: María Esperanza Casullo, Pierre Ostiguy"], img="talk-2023-07-saap.jpg"),
  tcard("Book launch", PIP, ["Department of Social and Political Sciences, University of Cyprus, Nicosia (in Greek)", "8 June 2023. Discussants: Antonis Ellinas, Giorgos Charalambous, Nayia Kamenou, Venetia Papa"], img="talk-2023-06-ucy.jpg"),
  tcard("Seminar", "Populism and Anti-Populism in the Age of Fake News", ["CIES-Iscte Monthly Seminar on Social Movements and Political Action, Lisbon (online)", "26 April 2023"], img="talk-2023-04-lisbon.jpg", links=[("Watch the video", "https://www.youtube.com/watch?v=X3ZPRTJGqL8")]),
 ],
 "2022": [
  tcard("Public lecture", "The meaning of “populism” in experts', journalists' and politicians' discourse: consequences, challenges, reflections", ["European Union House, Nicosia (in Greek)", "27 May 2022"], img="talk-2022-05-eu-house.jpg"),
 ],
}
talks_main = head("Talks", "Book presentations, seminars and public lectures. Select a poster to view it in full.") + '<section class="band" style="padding-top:0"><div class="wrap">' + "".join(
    f'<h2 class="year">{y}</h2><div class="tgrid">{"".join(c)}</div>' for y, c in talks.items()) + '</div></section>'


# ---------------- CONTACT ----------------
W3F_KEY = "d17d3a52-3966-4f2b-bb71-543c03ae8fbd"
contact_main = head("Contact", "For research collaborations, speaking invitations or media enquiries, send a message and I will reply by email. I use this form instead of publishing my email address, to avoid spam. Your email address is used only to reply to you and is not added to any mailing list.") + f'''<section class="band" style="padding-top:0"><div class="wrap">
<form class="cform" id="cform" action="https://api.web3forms.com/submit" method="POST">
  <input type="hidden" name="access_key" value="{W3F_KEY}">
  <input type="hidden" name="from_name" value="giorgosvenizelos.com">
  <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <label>Name<input name="name" required autocomplete="name"></label>
  <label>Email<input name="email" type="email" required autocomplete="email"></label>
  <label>Subject<input name="subject" required></label>
  <label>Message<textarea name="message" rows="7" required></textarea></label>
  <button class="btn" type="submit">Send message</button>
  <p class="cstatus" id="cstatus" role="status"></p>
</form>
<script>
document.getElementById("cform").addEventListener("submit", async function (e) {{
  e.preventDefault();
  var f = e.target, st = document.getElementById("cstatus"), b = f.querySelector("button");
  b.disabled = true; st.textContent = "Sending…";
  try {{
    var r = await fetch(f.action, {{method: "POST", headers: {{"Accept": "application/json"}}, body: new FormData(f)}});
    var j = await r.json();
    if (j.success) {{ f.reset(); st.textContent = "Thank you. Your message has been sent."; }}
    else {{ st.textContent = "Sorry, the message could not be sent. Please try again later."; }}
  }} catch (err) {{ st.textContent = "Sorry, the message could not be sent. Please try again later."; }}
  b.disabled = false;
}});
</script>
</div></section>'''
# ---------------- BOOK ----------------
ROUT = "https://www.routledge.com/Populism-in-Power-Discourse-and-Performativity-in-SYRIZA-and-Donald-Trump/Venizelos/p/book/9781032397177"
reviews = [
 ("review-lse.jpg", "“Trump's authoritarian narratives should not be conflated with populism”", "LSE Review of Books", "Georgios Samaras", "https://blogs.lse.ac.uk/lsereviewofbooks/2023/07/05/book-review-populism-in-power-discourse-and-performativity-in-syriza-and-donald-trump-giorgos-venizelos/"),
 ("review-psr.jpg", "“This book pushes forward the study of populism in power in new directions”", "Political Studies Review", "Petar Bankov", "https://drive.google.com/file/d/181gZ0ifIR3rPZl1zNhc3FwK_lYY0hRKj/view"),
 ("review-populism.jpg", "“Mainstream perspectives are insufficient to make full sense of populism”", "Populism", "Angelos Chrysogelos", "https://drive.google.com/file/d/1tH6dmI-F-8qOLWxANn-RLI4ocBo7bkzz/view"),
 ("review-ceu.jpg", "Populism in Greece and the USA", "CEU Review of Books", "Francesco Campo", "https://ceureviewofbooks.com/review/populism-in-greece-and-the-usa/"),
]
gallery = ["Wilkes-Barre, Pennsylvania (2020)", "Somewhere outside Scranton, Pennsylvania (2020)", "Veteran banners somewhere outside Scranton, Pennsylvania", "Evangelicals for Trump event, Cincinnati, Ohio (2020)", "Evangelicals for Trump event, Cincinnati, Ohio (2020)", "Trump Tower, New York (2020)", "American Legion, Post 41, Phoenix (2020)", "Abandoned business, Athens (2018)", "Banal nationalism, somewhere in Greece (2018)", "VIOME occupied factory, Thessaloniki (2018)", "VIOME exports, solidarity economy", "SYRIZA rally, Thessaloniki (2019)"]
endorse = [
 ("It was once assumed that populists could not survive once in power, but recent history has shown us how very wrong this assumption was. Comparing two of the most important cases of populism in power on the left and the right in recent years – the cases of SYRIZA in Greece and Donald Trump in the US respectively – Giorgos Venizelos’ masterful book pushes our understanding of the phenomenon of populism forward in several ways. It works across regional and ideological lines, interrogates the relationship between populism and anti-populism, and creatively analyses populist discourse, visuals and performances to make sense of how and why populism operates and sometimes changes when in power. Theoretically sophisticated yet empirically grounded, cleverly argued and methodologically innovative, it is required reading not only for those interested in populism, but in the rapidly changing landscape of contemporary politics more generally.", "Benjamin Moffitt, Associate Professor, Australian Catholic University"),
 ("This book recasts the debate over populism in power by examining its varied effects on democracy and its performative mode of governance. As Giorgos Venizelos explains, populist discourse, performativity and identification may be forged in opposition, but they hardly disappear once populists take power. Through a comparative analysis of left-wing populism in Greece and right-wing populism in the U.S., Venizelos breaks new ground in showing how populism adapts to governing responsibilities and transforms ‘the people’ in different institutional contexts. This book is a major contribution to the study of populism’s dynamic properties and the socio-cultural bases of its appeal.", "Kenneth M. Roberts, Professor of Government, Cornell University"),
 ("In the crowded field of populism studies, Giorgos Venizelos persuades with his illuminating comparison of diametrically opposed types of populists in government. His meticulous in-depth studies of Syriza and Trump show that populists succeed in reinventing and recalibrating their populist discourse once in office but do so in different ways given their ideological roots. His book is a must read for any scholar wanting to understand the impact populists might have on liberal democracy.", "Sarah de Lange, Professor of Political Pluralism, University of Amsterdam"),
]
book_main = f'''<section class="band"><div class="wrap"><p class="back"><a href="books.html">← All books</a></p></div><div class="wrap book-top">
  <a class="cover-img" href="{ROUT}"><img src="img/book-cover.jpg" width="518" height="777" alt="Cover of Populism in Power (Routledge)"></a>
  <div class="prose">
    <h1>Populism in Power</h1>
    <p class="role">Discourse and Performativity in SYRIZA and Donald Trump · Routledge, 2023</p>
    <p class="pills"><a class="btn" href="{ROUT}">Publisher's website</a> <a class="pill" href="https://www.researchgate.net/publication/369222111_Populism_in_Power_Discourse_and_Performativity_in_SYRIZA_and_Donald_Trump">Read excerpts</a></p>
    <h2 class="small">About</h2>
    <p>Shifting attention away from policy achievements and effects on democracy, this book focuses on the charismatic function of populist discourse – comprising antagonistic narratives, transgressive style and appeals to the common people.</p>
    <p>The book puts forward an integrative approach that brings together discourse analysis, analysis of digital media, in-depth interviews and ethnographic methods, and places into comparative perspective the cases of SYRIZA in Greece and Donald Trump in the United States. Theorising populism through the lens of collective identification, Venizelos places the rhetorical and emotional dynamics of populist performativity at the core of the analysis, offering a rigorous yet flexible conceptualisation of populism in power. Against theoretical expectations, findings suggest that both SYRIZA and Trump retained, to different degrees, their populist character in power, although their style and vision differed vastly.</p>
    <p>This book urges researchers, journalists and politicians to adopt a reflexive approach to analysing the political implications of populism for politics, polity and society, and to challenge the normatively charged definitions that are uncritically reproduced in the public sphere. It will appeal to researchers of political theory, populism, comparative politics, sociologists and ethnographers.</p>
  </div>
</div></section>
<section class="band soft"><div class="wrap"><h2>Endorsements</h2><div class="quotes">{"".join(f'<blockquote><p>“{q}”</p><footer>{w}</footer></blockquote>' for q, w in endorse)}</div></div></section>
<section class="band"><div class="wrap"><h2>Reviews</h2><div class="rgrid">{"".join(f'<a class="rcard" href="{h}"><img src="img/{i}" alt="" loading="lazy"><span class="rq">{t}</span><span class="rs">{s}</span><span class="rw">{w}</span></a>' for i, t, s, w, h in reviews)}</div></div></section>
<section class="band" style="padding-top:0"><div class="wrap"><h2>Fieldwork gallery</h2><p class="muted">Photographs from fieldwork in the United States and Greece, 2018 to 2020.</p><div class="ggrid">{"".join(f'<figure><a href="img/gallery-{k+1:02d}.jpg"><img src="img/gallery-{k+1:02d}.jpg" alt="{E(c)}" loading="lazy"></a><figcaption>{c}</figcaption></figure>' for k, c in enumerate(gallery))}</div></div></section>'''

# ---------------- RESEARCH ----------------
def doi(u): return f' <a href="{u}">{u.replace("https://", "")}</a>'
pubs = [
 ("2025", 'Yanchenko, K., Lipiński, A. &amp; Venizelos, G. “We, the … elites? Anti-elitism of governing populist parties in Poland, Greece, and Ukraine.” <em>Journal of Contemporary European Studies</em>.' + doi("https://doi.org/10.1080/14782804.2025.2505147")),
 ("2024", 'Venizelos, G. “(Anti-)Populism and Post-truth.” In S. Newman &amp; M. Conrad (eds), <em>Post-Truth Populism</em>. Palgrave Studies in European Political Sociology. Cham: Palgrave Macmillan.' + doi("https://doi.org/10.1007/978-3-031-64178-7_4")),
 ("2024", 'Venizelos, G. &amp; Trimithiotis, D. “Analyzing pro-vax discourse during the pandemic: Techno-scientism, elitism, anti-populism.” <em>The Communication Review</em>.' + doi("https://doi.org/10.1080/10714421.2024.2378576")),
 ("2024", 'Venizelos, G. &amp; Markou, G. “Populism in Opposition and in Government.” In Y. Stavrakakis &amp; G. Katsambekis (eds), <em>Research Handbook on Populism</em>. Cheltenham: Edward Elgar.'),
 ("2023", 'Venizelos, G. “‘The People’ in Nationalism, Populism, and Popular Culture.” In J. Chacko Chennattuserry, M. Deshpande &amp; P. Hong (eds), <em>Encyclopedia of New Populism and Responses in the 21st Century</em>. Singapore: Springer.' + doi("https://doi.org/10.1007/978-981-16-9859-0_279-1")),
 ("2022", 'Venizelos, G. “Donald Trump in Power: Discourse, Performativity, Identification.” <em>Critical Sociology</em>.' + doi("https://doi.org/10.1177/08969205221118223")),
 ("2022", 'Venizelos, G. “Populism in Power.” In L. Manucci (ed.), <em>The Populism Interviews: A Dialogue with Leading Experts</em>. London: Routledge.'),
 ("2022", 'Venizelos, G. &amp; Stavrakakis, Y. “Bound to fail? Assessing contemporary left populism.” <em>Constellations</em>.' + doi("https://doi.org/10.1111/1467-8675.12638")),
 ("2021", 'Galanopoulos, A. &amp; Venizelos, G. “Anti-populism and populist hype during the COVID-19 pandemic.” <em>Representation</em>.' + doi("https://doi.org/10.1080/00344893.2021.2017334")),
 ("2021", 'Venizelos, G. “Populism or Nationalism? The paradoxical non-emergence of populism in Cyprus.” <em>Political Studies</em>.' + doi("https://doi.org/10.1177/0032321721989157")),
 ("2020", 'Venizelos, G. “Populism and the digital media: a necessarily symbiotic relationship?” In R. Breeze &amp; A.M. Fernández Vallejo (eds), <em>Politics and populism across modes and media</em>. Bern: Peter Lang.'),
 ("2019", 'Venizelos, G., Galanopoulos, A. &amp; Zicman de Barros, T. “Is there a left-wing anti-populism? Meet Slavoj Žižek.” <em>International Journal of Žižek Studies</em> 13(3).'),
]
forthcoming = [
 ("", 'Venizelos, G., Kioupkiolis, A. &amp; Dimitriou, G. “Crisis as Governance: Neoliberal Transformations and the Limits of Left Radicalism in Greece and Spain (2010–2019).” <em>Journal for the Study of Radicalism</em>.'),
 ("", 'Venizelos, G. “The global diffusion of US anti-populism: From the revisionists to the new mainstream.” In T.S. Baykan (ed.), edited volume on anti-populism. Springer Nature.'),
 ("", 'Venizelos, G. “Anti-Populism in Political Communication.” Chapter in a Routledge handbook (in revision).'),
 ("", 'Venizelos, G. “Anti-Intellectualism and (Anti-)Populism.” Chapter in an edited volume.'),
 ("", 'Venizelos, G. “Anti-Populism and Post-Truth.” In <em>Nomos Handbook on Anti-Populism</em>.'),
]
def plist(items): return '<ol class="pubs">' + "".join(f'<li><span class="py">{y}</span><span>{t.replace("Venizelos, G.", "<strong>Venizelos, G.</strong>")}</span></li>' for y, t in items) + "</ol>"
research_main = head("Research", "Publications") + f'''<section class="band" style="padding-top:0"><div class="wrap">
<h2>Books</h2>{plist([("2025", 'Venizelos, G., Dimitriou, G. &amp; Kioupkiolis, A. <a href="governmentalities-of-crisis.html"><em>Governmentalities of Crisis: Greece–Spain. From democratic resistances to the consolidation of authoritarian neoliberalism and beyond</em></a> [<span lang="el">Κυβερνολογικές της κρίσης: Ελλάδα–Ισπανία. Από τις δημοκρατικές αντιστάσεις στην εμπέδωση του αυταρχικού νεοφιλελευθερισμού και πέρα από αυτόν</span>]. Athens: Nissos (in Greek).'), ("2023", f'Venizelos, G. <a href="populism-in-power.html"><em>{PIP}</em></a>. London: Routledge.')])}
<h2>Articles and book chapters</h2>{plist(pubs)}
<h2>Book reviews</h2>{plist([("2020", 'Venizelos, G. “Left-wing populism? In Europe? Yes, Please!” <em>European Political Science</em> 19.' + doi("https://doi.org/10.1057/s41304-020-00244-3"))])}
<h2>Forthcoming</h2>{plist(forthcoming).replace('class="pubs"', 'class="pubs fc"').replace('<span class="py"></span>', "")}
</div></section>'''

# ---------------- TEACHING ----------------
courses = [
 ("course-political-communication.jpg", "Political Communication", "Department of Communication and Marketing, Cyprus University of Technology · since 2025",
  "This course introduces the classic theories of political communication, such as framing, agenda setting and the effects of media ownership on the public sphere and democracy. It approaches political communication as a multidimensional practice of meaning-making, carried through speech, the written word and non-verbal forms such as cartoons, symbols, sound, body language, dress and aesthetics, and traces its development from Aristotelian rhetoric to the so-called ‘age of post-truth’, disinformation and conspiracy theories. Guest practitioners and artists bring first-hand insight into how the political is constructed, how crises are managed, and how political messages travel through culture beyond institutional settings."),
 ("course-communication-theory.jpg", "Communication Theory", "Department of Communication and Marketing, Cyprus University of Technology · since 2025",
  "This course traces the passage from structuralism to post-structuralism in the study of communication as a social, political and cultural phenomenon. It begins with Marx on production, ideology and communication, extending to today’s communicative capitalism, algorithms and the platform economy, and moves to the Frankfurt School’s critique of the culture industry, advertising and mass society. It then turns to Saussure’s linguistics and Barthes’s semiotics, Stuart Hall’s work on representation and stereotypes, and post-structuralist theories of discourse, equipping students to analyse critically how meaning is produced in contemporary society."),
 ("course-intro-political-science.jpg", "Introduction to Political Science", "Department of Communication and Marketing, Cyprus University of Technology · since 2025",
  "This course offers a critical introduction to the study of politics. Moving beyond the conventional view of political science as a neutral or purely empirical discipline, it invites students to reflect on how politics is constituted through power, discourse and ideology. Through classical and contemporary readings, it examines core concepts such as the state, democracy, ideology and representation, alongside contemporary phenomena such as polycrisis (economic, health and ecological) and the resurgence of radical and populist politics on both the left and the right."),
 ("course-populism.jpg", "Populism, Anti-Populism &amp; Democracy", "Department of Communication and Marketing, Cyprus University of Technology · Spring 2025",
  "Since the 2008 financial crisis, the term ‘populism’ has dominated public discourse, as the rise of populist movements and parties has reshaped the global political landscape. Moving beyond stereotypical – and often anti-populist – analyses that conflate populism with nationalism, the far right, demagoguery, and authoritarianism, this course provides a critical introduction to the definition of populism and a thorough examination of empirical cases and the debates surrounding them. Focusing on diverse historical and contemporary examples of populism from around the world, the course explores how different typologies of populism (left, right, and centre; progressive and reactionary; inclusionary and exclusionary) can have varying (positive or negative) impacts on democracy and society. Offering a comprehensive account, the course considers multiple dimensions of the populist phenomenon – including the ideologies that accompany populism, its transgressive style and aesthetics, and the politics of the body."),
 ("course-left-radicalism.jpg", "Left Radicalism", "Department of Social and Political Sciences, University of Cyprus · Spring 2023",
  "This course explored the genealogy of radical left politics from Marx to the present, examining various understandings of political agency, strategy and action across time and space. While the conventional literature on ‘left radicalism’ focuses almost exclusively on (1) hegemonic philosophical paradigms within the socialist tradition, (2) political parties, (3) the post-communist context after 1989 and (4) the European framework more broadly, this course shed light on less explored currents within left radicalism, including the various waves of feminism, environmentalism (degrowth), Black movements (from the Civil Rights movement to Black Lives Matter) as well as left-wing populism within and beyond the European context (the anti-austerity left, Occupy, the pink tide)."),
 ("course-southern-europe.jpg", "The Comparative Politics of Southern Europe", "Department of Social and Political Sciences, University of Cyprus · Spring 2023",
  "Despite their differences, the countries of Southern Europe are often studied as a region with shared political, historical, and institutional traits. This typically includes Greece, Spain, Italy, and Portugal, with Cyprus more recently added. This course provides a comparative account of these cases, discussing both common and distinct characteristics. The course explored key historical moments in each country, including the rise and fall of dictatorships, war and inter-communal conflict, processes of re-democratisation and political participation, as well as the triumph of technocracy, the economic crash after 2008, the politics of debt and austerity, and the socio-political mobilisation opposing neoliberalism that temporarily dislocated party systems across the region."),
 ("course-political-sociology.jpg", "Political Sociology", "Department of Social and Political Sciences, University of Cyprus · Summer 2023",
  "The course focuses on key concepts such as ‘power’, the ‘state’ and the ‘nation’, which have occupied the principal theorists of political sociology, including Thomas Hobbes, Karl Marx, Max Weber and Émile Durkheim. By examining these concepts critically, students develop knowledge and critical thinking on questions that continue to concern not only the field of political sociology but also wider public debate. The course also examines how political sociology can be renewed through the lens of post-structuralist theorists, such as Michel Foucault and Ernesto Laclau, who propose critical approaches to the analysis of power as well as to forms of resistance against it. The second half of the course focuses on concrete examples to examine how these theories fit, or can be used, to analyse contemporary society and politics."),
]
teaching_main = head("Teaching") + '<section class="band" style="padding-top:0"><div class="wrap clist">' + "".join(
    f'<article class="course">{f'<span class="cimg"><img class="bg" src="img/{i}" alt="" loading="lazy" aria-hidden="true"><img class="fg" src="img/{i}" alt="" loading="lazy"></span>' if i else '<span class="noimg"></span>'}<div><h2>{t}</h2><p class="source">{m}</p>{f"<p>{d}</p>" if d else ""}</div></article>' for i, t, m, d in courses) + '</div></section>'

# ---------------- PSG ----------------
issues = [("No. 5", "June 2022", "", "media/populism-newsletter-5.pdf"),
          ("No. 4", "July 2021", "", "media/populism-newsletter-4.pdf"),
          ("No. 3", "February 2021", "", "media/populism-newsletter-3.pdf"),
          ("No. 2", "July 2020", "", "media/populism-newsletter-2.pdf"),
          ("No. 1", "October 2019", "", "media/populism-newsletter-1.pdf")]
def toc_item(n, d, x, u):
    num = n.split()[-1]
    img = f'<img src="img/psg-issue-{num}.jpg" alt="Cover of Populism, issue {num}" loading="lazy">'
    cover = f'<a href="{u}" title="Read issue {num} (PDF)">{img}</a>' if u else img
    cap = f'<b>{n}</b><br>{d}' + (f'<br><a href="{u}">Read (PDF)</a>' if u else '<br><span>PDF to follow</span>')
    return f'<li>{cover}<p>{cap}</p></li>'
toc_items = "".join(toc_item(*i) for i in issues)
psg_main = head("Populism Specialist Group") + f'''<section class="band" style="padding-top:0"><div class="wrap prose-wide">
<p class="psg-roles">Co-convenor since 2019 · Communications Officer, 2019–2022 · Founding editor of <em>Populism</em></p>
<p>Since 2019 I have co-convened the <a href="https://www.psapopulism.org/">Populism Specialist Group</a> of the Political Studies Association (UK), one of the Association's largest specialist groups. The group brings together scholars of populism and fosters critical dialogue on contemporary democratic politics and the place of populism within it.</p>
<p>Each year the group organises between nine and eleven panels at the PSA Annual International Conference and holds its own annual workshop. Since 2019 the workshop has met at Loughborough University (2019), the University of Brighton (2022), the University of Leeds (2023), the Democracy Institute of Central European University in Budapest (2024), Thessaloniki (2025) and Université Bourgogne Europe in Dijon (2026), with two online editions during the pandemic and a joint conference at the Free University of Berlin in 2021.</p>
<div class="pstrip p4"><img src="img/psg-4.jpg" alt="Discussion at a Populism Specialist Group event" loading="lazy"><img src="img/psg-1.jpg" alt="Populism Specialist Group workshop" loading="lazy"><img src="img/psg-2.jpg" alt="Populism Specialist Group panel" loading="lazy"><img src="img/psg-3.jpg" alt="Discussion at a Populism Specialist Group event" loading="lazy"></div>
<h2>The newsletter</h2>
<p>As the group's Communications Officer from 2019 to 2022, I founded and edited <em>Populism</em>, its newsletter, published between 2019 and 2022. Each issue combined interviews with leading scholars, commentary on current events, book reviews, publication alerts and reports on the group's activities.</p>
<ul class="covers">{toc_items}</ul>
</div></section>'''

# ---------------- CV ----------------
CV = "media/giorgos-venizelos-cv.pdf"
cv_main = head("Curriculum Vitae") + f'''<section class="band" style="padding-top:0"><div class="wrap cvwrap">
<p class="cvline"><a href="{CV}" target="_blank" rel="noopener">Open the CV in a new tab (PDF, 3 pages)</a> <span>· Last updated December 2026</span></p>
<div class="cvpages">{"".join(f'<a href="{CV}" target="_blank" rel="noopener"><img src="img/cv-page-{i}.jpg" alt="CV, page {i} of 3" loading="{"eager" if i==1 else "lazy"}"></a>' for i in (1,2,3))}</div>
</div></section>'''

GOV_GR = "Κυβερνολογικές της κρίσης: Ελλάδα–Ισπανία"
books_main = head("Books") + f'''<section class="band" style="padding-top:0"><div class="wrap bgrid">
<a class="bk" href="governmentalities-of-crisis.html"><img src="img/book2-cover.jpg" alt="Cover of {GOV_GR}"><span class="bt">Governmentalities of Crisis: Greece–Spain</span><span class="bs"><em>From democratic resistances to the consolidation of authoritarian neoliberalism and beyond</em></span><span class="bs bo" lang="el">{GOV_GR}. Από τις δημοκρατικές αντιστάσεις στην εμπέδωση του αυταρχικού νεοφιλελευθερισμού και πέρα από αυτόν</span><span class="bs">With Giorgos Dimitriou and Alexandros Kioupkiolis · Nissos, 2025 (in Greek)</span></a>
<a class="bk" href="populism-in-power.html"><img src="img/book-cover.jpg" alt="Cover of Populism in Power"><span class="bt">Populism in Power</span><span class="bs">Discourse and Performativity in SYRIZA and Donald Trump · Routledge, 2023</span></a>
</div></section>'''
N247 = "https://www.news247.gr/politiki/pos-ftasame-stin-edraiosi-tou-aftarxismou-simera/"
ALTER = "https://alterthess.gr/kinima-kyvernisi-aristera-toy-christoy-laskoy/"
JACGR = "https://jacobin.gr/gia-to-vivlio-ton-g-venizelou-g-dimitriou-a-kioupkioli-kyvernologikes-tis-krisis-apo-tis-dimokratikes-antistaseis-stin-ebedosi-tou-aftarchikou-neofileleftherismou-kai-pera-apo-afton/"
gov_press = [
    mcard("Why Cyprus never had its own SYRIZA", PH_EN, "Phileleftheros, 27 September 2026 · interview",
          "An interview on the book, and on why the bailout and the deposit haircut in Cyprus produced no new left-wing force comparable to SYRIZA in Greece or Podemos in Spain.",
          extra=PHPDF, logo=("logo-philenews.svg", "#ffffff")),
    mcard("Η δημοκρατία στην εποχή της μόνιμης και διαρκούς κρίσης", POL, "Politis, 27 September 2026 · interview",
          "An interview with the authors on how austerity became a permanent mode of governance in Greece and Spain, and on the forms of democratic resistance it provoked.",
          extra=POLPDF, lang="el", logo=("logo-politis.png", "#ffffff")),
    mcard("Πώς φτάσαμε στην εδραίωση του αυταρχισμού σήμερα;", N247, "News 24/7, May 2026 · article",
          "An article by one of the co-authors, drawing on the book, on how the governance of the post-2008 crisis prepared the ground for today's authoritarian turn.",
          gr=N247, lang="el", logo=("logo-news247.svg", "#ffffff")),
    mcard("Κίνημα, κυβέρνηση, Αριστερά", ALTER, "Alterthess, April 2026 · review",
          "A review of the book centred on the relationship between social movements, government and the left, and on the place of SYRIZA within it.",
          gr=ALTER, lang="el", logo=("logo-alterthess.svg", "#b32d24")),
    mcard("Για το βιβλίο «Κυβερνολογικές της κρίσης»", JACGR, "Jacobin Greece, March 2026 · review",
          "A review of the book, which grew out of a research project on the economic crisis as a strategy of governance in Greece and Spain.",
          gr=JACGR, lang="el", logo=("logo-jacobin-gr.svg", "#ed0000")),
]
gov_pres = [
  ("Athens", "Themelio bookshop", "Mar", "2026"),
  ("Limassol", "Cyprus University of Technology", "Sep", "2026"),
  ("Nicosia", "Prozak café", "Sep", "2026"),
]
gov_main = f'''<section class="band"><div class="wrap"><p class="back"><a href="books.html">← All books</a></p></div><div class="wrap book-top">
  <div class="cover-img"><img src="img/book2-cover.jpg" width="575" height="790" alt="Cover of {GOV_GR}"></div>
  <div class="prose">
    <h1>Governmentalities of Crisis: Greece–Spain</h1>
    <p class="subtitle">From democratic resistances to the consolidation of authoritarian neoliberalism and beyond</p>
    <p class="orig" lang="el"><span class="ot">{GOV_GR}</span><br>Από τις δημοκρατικές αντιστάσεις στην εμπέδωση του αυταρχικού νεοφιλελευθερισμού και πέρα από αυτόν</p>
    <p class="source">Giorgos Venizelos, Giorgos Dimitriou and Alexandros Kioupkiolis · Nissos, Politeies series, 2025 (in Greek)</p>
    <h2 class="small">About</h2>
    <p>This book examines the economic crisis in Greece and Spain as a mode of governing rather than a temporary emergency. It traces how austerity, debt and a pervasive discourse of crisis reshaped democratic politics across the decade that followed 2008: from the democratic resistance of the square movements and the new parties of the left, to the consolidation of authoritarian neoliberalism and the prospects beyond it.</p>
  </div>
</div></section>
<section class="band cal-sec"><div class="wrap">
  <h2>Presentations <span class="note">(in Greek)</span></h2>
  <ol class="cal">{"".join(f'<li><span class="cd"><b>{m}</b>{y}</span><span class="ct"><b>{c}</b>{v}</span></li>' for c,v,m,y in gov_pres)}</ol>
</div></section>
<section class="band soft"><div class="wrap">
  <h2>In the press</h2>
  <div class="mlist">{"".join(gov_press)}</div>
</div></section>
<section class="band"><div class="wrap">
  <h2>On the radio</h2>
  <div class="mlist">{mcard("Radio discussion of the book", "media/mega-news-2026-12-05.mp3", "Mega News 104.6, <span lang=\"el\">«Μη με ξυπνάς από τις έξι»</span>, 5 December 2026 · 16 min",
      "One of the book's co-authors discusses the book on Greek radio (in Greek).",
      img="radio-mega-news.jpg", extra='<audio class="audio" controls preload="none" src="media/mega-news-2026-12-05.mp3">Your browser cannot play this recording.</audio>')}</div>
</div></section>'''

home_main = open(os.path.join(B, "home_main.html")).read()
pages = {
 "index.html": ("Home", "Personal academic homepage of a political scientist: biography beside a square portrait, research overview on populism and anti-populism, and a contact section with an email button and profile links.", home_main),
 "books.html": ("Books", "Books page showing two book covers, each linking to its own page.", books_main),
 "governmentalities-of-crisis.html": ("Governmentalities of Crisis", "Book page for a co-authored Greek-language book on crisis governance in Greece and Spain: cover, description, presentations and press.", gov_main),
 "populism-in-power.html": ("Populism in Power", "Book page for an academic monograph on populism in power: cover, description, publisher links, endorsements, reviews and a fieldwork photo gallery.", book_main),
 "research.html": ("Research", "List of academic publications: a monograph, peer-reviewed articles, book chapters and a book review, with DOI links.", research_main),
 "media.html": ("Media", "Media page of an academic: podcast episodes with embedded players, op-eds, conversations with scholars and interviews, each as a uniform card with language links.", media_main),
 "talks.html": ("Talks", "Talks and book presentations grouped by year as poster cards with venue, date and discussants.", talks_main),
 "teaching.html": ("Teaching", "University courses taught, with department, term and course descriptions.", teaching_main),
 "populism-specialist-group.html": ("Populism Specialist Group", "About an academic specialist group on populism and its newsletter issues.", psg_main),
 "contact.html": ("Contact", "Contact page with a short form: name, email, subject and message.", contact_main),
 "cv.html": ("CV", "Curriculum vitae page with a link to the PDF.", cv_main),
}
for f, (t, s, m) in pages.items():
    open(os.path.join(OUT, f), "w").write(page(f, t, s, m))
print("ok", len(pages))
