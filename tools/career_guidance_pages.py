#!/usr/bin/env python3
"""
Page bodies for the Career Guidance section:

    /career-guidance/               Start here
    /career-guidance/after-matric/  Dates, APS calculator, universities, TVETs, bursaries
    /career-guidance/find-a-job/    First or next job, free tools, employer careers pages

generate.py imports build(WHATSAPP_SVG) and registers the returned pages.
The APS calculator and the bursary "closed" labels live in assets/career-guidance.js.
Styles are the "CAREER GUIDANCE" block at the end of assets/styles.css (cg- classes).

Dates and outside links were last checked on 7 December 2026. Recheck them in early
January 2027 and update the "Last checked" lines below when you do.
"""
import html

WA_BOOK = ("https://wa.me/27832610754?text=Hi%20Lucy%2C%20I%27d%20like%20to%20book%20a%20free%20"
           "15-minute%20career%20guidance%20call.")
LAST_CHECKED = "7 December 2026"


def esc(s):
    return html.escape(s, quote=True)


def link(href, text, cls=""):
    """Internal links and anchors open in place; outside sites open in a new tab."""
    c = f' class="{cls}"' if cls else ""
    if href.startswith("http"):
        return f'<a href="{esc(href)}"{c} target="_blank" rel="noopener">{text}</a>'
    return f'<a href="{esc(href)}"{c}>{text}</a>'


def subnav(active):
    items = [("/career-guidance/", "Start here"),
             ("/career-guidance/after-matric/", "After Matric"),
             ("/career-guidance/find-a-job/", "Find a Job")]
    current = ' aria-current="page"'
    links = "".join(
        f'<a href="{h}"{current if h == active else ""}>{t}</a>' for h, t in items)
    return f'<div class="cg-subnav" role="navigation" aria-label="Career guidance pages"><div class="cg-subnav-inner">{links}</div></div>'


def link_group(title, links, tag="h3"):
    items = "".join(link(h, t) for h, t in links)
    return f'<div class="cg-linkgroup"><{tag}>{title}</{tag}>{items}</div>'


def cta(title_html, text, second_href, second_label, WHATSAPP_SVG):
    return f'''<section class="cta">
  <h2>{title_html}</h2>
  <p>{text}</p>
  <div class="cta-btns">
    <a href="{WA_BOOK}" class="btn-whatsapp" target="_blank" rel="noopener">{WHATSAPP_SVG}Book my free call</a>
    <a href="{second_href}" class="btn-secondary">{second_label}</a>
  </div>
  <p class="cg-cta-note"><strong>Under 18?</strong> Please ask a parent or guardian to contact me and join the call with you.</p>
</section>'''


# ------------------------------------------------------------------ data
UNIVERSITIES = [
    ("Eastern Cape", [("https://www.mandela.ac.za/", "Nelson Mandela University"), ("https://www.ru.ac.za/", "Rhodes University"),
                      ("https://www.ufh.ac.za/", "University of Fort Hare"), ("https://www.wsu.ac.za/", "Walter Sisulu University")]),
    ("Free State", [("https://www.cut.ac.za/", "Central University of Technology"), ("https://www.ufs.ac.za/", "University of the Free State")]),
    ("Gauteng", [("https://www.smu.ac.za/", "Sefako Makgatho Health Sciences University"), ("https://www.tut.ac.za/", "Tshwane University of Technology"),
                 ("https://www.uj.ac.za/", "University of Johannesburg"), ("https://www.up.ac.za/", "University of Pretoria"),
                 ("https://www.unisa.ac.za/", "UNISA (distance learning)"), ("https://www.vut.ac.za/", "Vaal University of Technology"),
                 ("https://www.wits.ac.za/", "Wits University")]),
    ("KwaZulu-Natal", [("https://www.dut.ac.za/", "Durban University of Technology"), ("https://www.mut.ac.za/", "Mangosuthu University of Technology"),
                       ("https://ukzn.ac.za/", "University of KwaZulu-Natal"), ("https://www.unizulu.ac.za/", "University of Zululand")]),
    ("Limpopo", [("https://www.ul.ac.za/", "University of Limpopo"), ("https://www.univen.ac.za/", "University of Venda")]),
    ("Mpumalanga", [("https://www.ump.ac.za/", "University of Mpumalanga")]),
    ("North West", [("https://www.nwu.ac.za/", "North-West University")]),
    ("Northern Cape", [("https://www.spu.ac.za/", "Sol Plaatje University")]),
    ("Western Cape", [("https://www.cput.ac.za/", "Cape Peninsula University of Technology"), ("http://www.sun.ac.za/", "Stellenbosch University"),
                      ("https://uct.ac.za/", "University of Cape Town"), ("https://www.uwc.ac.za/", "University of the Western Cape")]),
]

# Esayidi, Thekwini, Umgungundlovu and Lephalale have phone numbers only.
TVETS = [
    ("Eastern Cape", [("http://www.bccollege.co.za", "Buffalo City"), ("http://www.emcol.co.za", "Eastcape Midlands"),
                      ("http://www.ikhalacollege.co.za", "Ikhala"), ("http://www.ingwecollege.edu.za", "Ingwe"),
                      ("http://www.kinghintsacollege.edu.za", "King Hintsa"), ("http://www.ksdcollege.edu.za", "King Sabata Dalindyebo"),
                      ("http://www.lovedalecollege.co.za", "Lovedale"), ("http://www.pecollege.edu.za", "Port Elizabeth")]),
    ("Free State", [("http://www.flaviusmareka.net", "Flavius Mareka"), ("https://goldfieldstvet.edu.za/", "Goldfields"),
                    ("https://www.malutitvet.co.za/", "Maluti"), ("http://www.motheotvet.co.za", "Motheo")]),
    ("Gauteng", [("https://cjc.edu.za/", "Central Johannesburg"), ("http://www.eec.edu.za", "Ekurhuleni East"),
                 ("http://www.ewc.edu.za", "Ekurhuleni West"), ("http://www.sedcol.co.za", "Sedibeng"),
                 ("http://www.swgc.co.za", "South West Gauteng"), ("http://www.tnc.edu.za", "Tshwane North"),
                 ("http://www.tsc.edu.za", "Tshwane South"), ("http://www.westcol.co.za", "Western (Westcol)")]),
    ("KwaZulu-Natal", [("http://www.coastalkzn.co.za", "Coastal KZN"), ("http://www.elangeni.edu.za", "Elangeni"),
                       ("tel:0396840110", "Esayidi: 039 684 0110"), ("http://www.majuba.edu.za", "Majuba"),
                       ("http://www.mnambithicollege.co.za", "Mnambithi"), ("https://mthashanacollege.co.za/", "Mthashana"),
                       ("tel:0312508400", "Thekwini: 031 250 8400"), ("http://www.umfolozicollege.co.za", "Umfolozi"),
                       ("tel:0333412102", "Umgungundlovu: 033 341 2102")]),
    ("Limpopo", [("https://capricorncollege.edu.za/", "Capricorn"), ("tel:0147632252", "Lephalale: 014 763 2252"),
                 ("https://www.letcol.co.za/", "Letaba"), ("http://www.mopanicollege.edu.za", "Mopani South East"),
                 ("https://www.sekhukhunetvet.edu.za/", "Sekhukhune"), ("https://www.vhembecollege.edu.za/", "Vhembe"),
                 ("http://www.waterbergcollege.co.za", "Waterberg")]),
    ("Mpumalanga", [("http://www.ehlanzenicollege.co.za", "Ehlanzeni"), ("http://www.gscollege.co.za", "Gert Sibande"),
                    ("https://www.ntc.edu.za/", "Nkangala")]),
    ("North West", [("http://www.orbitcollege.co.za", "Orbit"), ("https://taletso.edu.za/", "Taletso"),
                    ("http://www.vuselelacollege.co.za", "Vuselela")]),
    ("Northern Cape", [("https://ncrtvet.com/", "Northern Cape Rural"), ("https://www.ncutvet.edu.za/homepage/", "Northern Cape Urban")]),
    ("Western Cape", [("http://www.bolandcollege.com", "Boland"), ("http://www.cct.edu.za", "College of Cape Town"),
                      ("http://www.falsebaycollege.co.za", "False Bay"), ("http://www.northlink.co.za", "Northlink"),
                      ("http://www.sccollege.co.za", "South Cape"), ("http://www.westcoastcollege.co.za", "West Coast")]),
]

EMPLOYERS = [
    ("Banking and finance", [("https://www.standardbank.com/sbg/careers", "Standard Bank"), ("https://jobs.nedbank.co.za/", "Nedbank"),
                             ("https://www.fnb.co.za/careers/experienced-hires.html", "FNB"),
                             ("https://www.capitecbank.co.za/about-us/careers/", "Capitec")]),
    ("Retail", [("https://shopriteholdings.co.za/careers.html", "Shoprite Group"), ("https://careers.woolworths.co.za/", "Woolworths"),
                ("https://careers.clicksgroup.co.za/", "Clicks Group"), ("https://pepkor.co.za/careers/", "Pepkor"),
                ("https://tfglimited.co.za/careers/opportunities/", "TFG")]),
    ("BPO and call centres", [("https://jobs.concentrix.com/south-africa/", "Concentrix"),
                              ("https://www.tp.com/en-za/locations/south-africa/careers/", "TP (Teleperformance)"),
                              ("https://jobs.foundever.com/go/South-Africa/9290900/", "Foundever")]),
    ("Technology and telecoms", [("https://jobs.telkom.co.za/", "Telkom"), ("https://careers.vodafone.com/", "Vodacom (Vodafone careers)"),
                                 ("https://www.bcx.co.za/careers/", "BCX"), ("https://www.altron.com/careers", "Altron")]),
    ("Healthcare", [("https://netcare.co.za/Careers/Vacancies", "Netcare"), ("https://www.lifehealthcare.co.za/careers/vacancies/", "Life Healthcare"),
                    ("https://careers.lancet.co.za/vacancy-posting.aspx", "Lancet Laboratories")]),
    ("Mining and energy", [("https://sasol.com/careers", "Sasol"), ("https://www.exxaro.com/careers/", "Exxaro"),
                           ("https://www.harmony.co.za/careers/current-vacancies/", "Harmony"),
                           ("https://www.valterraplatinum.com/working-here/opportunities-valterra/", "Valterra Platinum"),
                           ("https://www.sibanyestillwater.com/careers/", "Sibanye-Stillwater")]),
    ("Food and manufacturing", [("https://tigerbrands.com/careers/opportunities", "Tiger Brands"), ("https://rclfoods.com/careeropportunities/", "RCL Foods"),
                                ("https://jobs.toyota.co.za/", "Toyota South Africa"), ("https://www.bmwgroup.jobs/za/en/jobs.html", "BMW Group South Africa"),
                                ("https://barloworld.com/careers/vacancies/", "Barloworld")]),
    ("Hotels and tourism", [("https://www.southernsun.com/careers", "Southern Sun"), ("https://corporate.suninternational.com/careers", "Sun International"),
                            ("https://careers.marriott.com/", "Marriott and Protea Hotels")]),
    ("Transport and government", [("https://www.transnet.net/Career/pages/career.aspx", "Transnet"),
                                  ("https://www.dpsa.gov.za/", "Public Service Vacancy Circular")]),
]

# (name, ISO closing time for the "Closed for 2027" swap, badge text, description, link, link label)
BURSARIES = [
    ("Funza Lushaka", "2027-01-31T23:59:59+02:00", "Closes 31 January 2027",
     "For people who want to become teachers, especially in subjects that schools need. This date is for new applicants.",
     "https://www.education.gov.za/Programmes/FunzaLushaka.aspx", "See Funza Lushaka"),
    ("Heritage Bursary", "2027-01-31T23:59:59+02:00", "Closes 31 January 2027",
     "From the Department of Sport, Arts and Culture, for heritage-related studies. Check the approved fields before you apply.",
     "https://dsacevents.dsac.gov.za/dsacHer_Burs_Herit/application/form_login.php", "Apply on the department's site"),
    # Deadline came from another organisation, not Moshal. Recheck in January.
    ("Moshal Program", "2026-12-31T23:59:59+02:00", "Reported deadline: 31 December 2026",
     "For selected degrees. Household income must be R200 000 a year or less, with at least 70% in English, Maths, and Physics or Accounting.",
     "https://www.moshalprogram.org.za/candidates/", "See the Moshal Program"),
]

APS_FIELDS = [("aps-maths", "Mathematics"), ("aps-eng", "English"), ("aps-lang", "Second language"),
              ("aps-s1", "Subject 4"), ("aps-s2", "Subject 5"), ("aps-s3", "Subject 6"), ("aps-lo", "Life Orientation")]


def build(WHATSAPP_SVG):
    pages = {}

    # ============================================================== START HERE
    pages["hub"] = f'''<div class="page-header">
  <div class="section-label">Career Guidance</div>
  <h1>Not sure what comes next? <em>Start here.</em></h1>
  <p>Free, practical career guidance for South Africans who are choosing a path, starting out or changing direction.</p>
</div>
{subnav("/career-guidance/")}

<section class="cg-section cg-white">
  <div class="cg-wrap">
    <h2 class="cg-h2">Where are you right now?</h2>
    <div class="cg-grid">
      <a href="/career-guidance/after-matric/" class="explore-card cg-path reveal">
        <div class="explore-title">I'm finishing matric</div>
        <div class="explore-desc">Understand your results and find your options, whatever they say.</div>
        <span class="explore-arrow">After Matric →</span>
      </a>
      <a href="/career-guidance/find-a-job/" class="explore-card cg-path reveal">
        <div class="explore-title">I'm looking for my first job</div>
        <div class="explore-desc">Turn what you've studied and done into a role you can apply for.</div>
        <span class="explore-arrow">Find a Job →</span>
      </a>
      <a href="#changing" class="explore-card cg-path reveal">
        <div class="explore-title">I want to change direction</div>
        <div class="explore-desc">Work out what you can carry with you and what you need to learn.</div>
        <span class="explore-arrow">Changing direction ↓</span>
      </a>
    </div>
  </div>
</section>

<section id="changing" class="cg-section">
  <div class="cg-wrap cg-narrow">
    <div class="section-label">Changing direction</div>
    <h2 class="section-title">You're not starting <em>from zero</em></h2>
    <div class="divider"></div>
    <p class="cg-lead">Before you resign or sign up for a course, find out what you already have.</p>
    <ol class="cg-steps">
      <li>Name what you want to leave: the work, the workplace or the industry.</li>
      <li>List the skills you'd happily keep using.</li>
      <li>Speak to two people who do the job you're considering.</li>
      <li>Pick the one gap that matters most and work on it for 90 days.</li>
    </ol>
    <p class="cg-more"><a href="/learning-hub/free-assessment/">Explore your interests and work style →</a><a href="/services/">See the Career Development Roadmap →</a></p>
  </div>
</section>

<section class="cg-section cg-white">
  <div class="cg-wrap">
    <div class="section-label">Personal guidance</div>
    <h2 class="section-title">Want someone to <em>think it through</em> with you?</h2>
    <div class="divider"></div>
    <div class="cg-grid">
      <div class="cg-card cg-numbered"><span class="cg-num">1</span><h3>Take a free assessment</h3><p>Choose a personality, work style or career interest test. It gives us a starting point, not a verdict.</p></div>
      <div class="cg-card cg-numbered"><span class="cg-num">2</span><h3>Book a free 15-minute call</h3><p>Tell me where you are and what feels stuck. You'll leave with a clear next step.</p></div>
      <div class="cg-card cg-numbered"><span class="cg-num">3</span><h3>Get a roadmap if you need one</h3><p>The Career Development Roadmap covers your skills gaps, goals and action plan. From R500.</p></div>
    </div>
    <div class="cg-btns">
      <a href="{WA_BOOK}" class="btn-whatsapp" target="_blank" rel="noopener">{WHATSAPP_SVG}Book my free call</a>
      <a href="/learning-hub/free-assessment/" class="btn-primary cg-btn-outline">Take a free assessment</a>
    </div>
    <p class="cg-note"><strong>Under 18?</strong> Please ask a parent or guardian to contact me and join the call with you.</p>
  </div>
</section>

<section class="cg-section">
  <div class="cg-wrap cg-narrow">
    <h2 class="section-title">Common <em>questions</em></h2>
    <div class="divider"></div>
    <div class="cg-faq">
      <details open><summary>Is the guidance on this page free?</summary><p>Yes. The guides, the tools and the 15-minute call are free. You only pay if you choose a service such as the Roadmap.</p></details>
      <details open><summary>Will a test tell me which career to choose?</summary><p>No. The assessments are run by other websites and can help you notice patterns. Your circumstances, values and experience matter too.</p></details>
      <details open><summary>Is this psychological counselling?</summary><p>No. Flow Corner offers career guidance and coaching. It doesn't offer psychometric testing, diagnosis or therapy.</p></details>
      <details open><summary>Can you get me a job or a place to study?</summary><p>I can't promise either. I can help you understand your options, prepare properly and apply with a plan.</p></details>
    </div>
  </div>
</section>'''

    # ============================================================== AFTER MATRIC
    aps_inputs = "\n".join(
        f'''        <div class="cg-field"><label{' id="aps-maths-label"' if fid == "aps-maths" else ""} for="{fid}">{label}</label>
          <input id="{fid}" type="number" inputmode="numeric" min="0" max="100" step="1" placeholder="Mark %"></div>'''
        for fid, label in APS_FIELDS)

    def provinces(data):
        return "\n".join(link_group(p, links) for p, links in data)

    bursary_cards = "\n".join(
        f'''      <article class="cg-card cg-bursary">
        <h3>{name}</h3>
        <strong class="cg-badge" data-closes="{closes}">{badge}</strong>
        <p>{desc}</p>
        {link(href, label + " →", "cg-card-link")}
      </article>''' for name, closes, badge, desc, href, label in BURSARIES)

    pages["after_matric"] = f'''<div class="page-header">
  <div class="section-label">Career Guidance · After Matric</div>
  <h1>Matric results are one step. <em>They aren't the whole story.</em></h1>
  <p>Happy, disappointed or just confused, you still have choices. Find your dates, points, places to study and funding here.</p>
</div>
{subnav("/career-guidance/after-matric/")}

<section id="matric" class="cg-section cg-white">
  <div class="cg-wrap">
    <div class="cg-pills" role="navigation" aria-label="Matric guide"><a href="#aps">APS calculator</a><a href="#university">University</a><a href="#tvet">TVET colleges</a><a href="#bursaries">Bursaries</a><a href="#options">Results disappointed me</a></div>

    <h2 class="cg-h2">Dates to know</h2>
    <dl class="cg-dates">
      <div><dt>12 January 2027</dt><dd>Results day for NSC learners, as listed by the Western Cape. Confirm the time in your province.</dd></div>
      <div><dt>12 to 25 January 2027</dt><dd>Re-marks and re-checks in the Western Cape, online only and from a computer. Other provinces: ask your school.</dd></div>
      <div><dt>5 February 2027</dt><dd>Registration closes for the May/June 2027 exams, for people who wrote the November NSC from 2008 onwards. Confirm with your district office.</dd></div>
    </dl>
    <p class="cg-note">Last checked: {LAST_CHECKED}. Dates can change, so confirm them with your school or the {link("https://www.education.gov.za/", "Department of Basic Education")}. IEB and SACAI learners should check with their own exam body.</p>

    <h2 class="cg-h2 cg-gap">What does my pass let me study?</h2>
    <div class="cg-grid">
      <article class="cg-card cg-soft">
        <h3>Bachelor's pass</h3>
        <p>You can apply for a degree, a diploma or a higher certificate.</p>
        <p><strong>Minimum:</strong> 50% or more in four recognised 20-credit subjects, and 30% in the institution's teaching language.</p>
        <p><strong>Next:</strong> check the points and subjects your course asks for. The pass alone doesn't guarantee a place.</p>
      </article>
      <article class="cg-card cg-soft">
        <h3>Diploma pass</h3>
        <p>You can apply for a diploma or a higher certificate.</p>
        <p><strong>Minimum:</strong> 40% or more in four recognised 20-credit subjects, and 30% in the institution's teaching language.</p>
        <p><strong>Next:</strong> look at universities of technology, and ask whether the diploma can lead to a degree later.</p>
      </article>
      <article class="cg-card cg-soft">
        <h3>Higher certificate pass</h3>
        <p>You can apply for a higher certificate.</p>
        <p><strong>Minimum:</strong> a National Senior Certificate with 30% in the institution's teaching language.</p>
        <p><strong>Next:</strong> compare higher certificates with TVET college courses. Ask each one what it leads to.</p>
      </article>
    </div>
  </div>
</section>

<section id="aps" class="cg-section">
  <div class="cg-wrap">
    <div class="section-label">Free tool</div>
    <h2 class="section-title">Work out your <em>APS</em></h2>
    <div class="divider"></div>
    <p class="cg-lead">Your Admission Point Score (APS) turns your marks into points. Universities calculate it in different ways, so use this as a guide and check your course's own requirements.</p>
    <div class="cg-aps">
      <div class="cg-aps-fields">
        <div class="cg-field"><label for="mathsType">Which maths do you take?</label>
          <select id="mathsType"><option value="maths">Mathematics</option><option value="lit">Mathematical Literacy</option><option value="tech">Technical Mathematics</option></select></div>
{aps_inputs}
        <button type="button" id="aps-clear" class="cg-clear">Clear marks</button>
      </div>
      <div class="cg-aps-results" aria-live="polite">
        <div class="cg-score"><strong>UJ and UP method</strong><div id="aps-std" class="cg-score-num">–</div><span id="aps-std-note"></span></div>
        <div class="cg-score"><strong>Wits method</strong><div id="aps-wits" class="cg-score-num">–</div><span id="aps-wits-note"></span></div>
        <p id="aps-message" class="cg-note"></p>
      </div>
    </div>
    <p class="cg-after">UCT and other universities use their own systems. Check {link("https://www.uj.ac.za/admission-aid/new/", "UJ")}, {link("https://www.up.ac.za/", "UP")}, {link("https://www.wits.ac.za/undergraduate/entry-requirements", "Wits")} or your chosen university. Meeting the minimum points doesn't guarantee a place.</p>
  </div>
</section>

<section id="university" class="cg-section cg-white">
  <div class="cg-wrap">
    <div class="section-label">University</div>
    <h2 class="section-title">Applications and <em>registration</em></h2>
    <div class="divider"></div>
    <p class="cg-lead">Applying means asking for a place. Registering means confirming the place you've been offered. An offer isn't final until you register, so watch both deadlines.</p>
    <div class="cg-grid">
      <article class="cg-card">
        <h3>I applied for 2027</h3>
        <ol class="cg-steps cg-steps-sm">
          <li>Log in to each university's student portal and check your status. Check your email and SMSes too.</li>
          <li>Accept your offer before its deadline. A conditional offer depends on your final results.</li>
          <li>Find the first payment you need to make. Waiting for NSFAS or can't pay? Ask about postponing it.</li>
          <li>Register online, choose your modules and save your proof of registration.</li>
        </ol>
      </article>
      <article class="cg-card">
        <h3>I haven't applied for 2027</h3>
        <ol class="cg-steps cg-steps-sm">
          <li>Most applications have closed, but some courses may still have space. Check each university's own website.</li>
          <li>For DUT, MUT, UKZN and UNIZULU, check the {link("https://www.cao.ac.za", "Central Applications Office")}. Late applications cost more and not every course takes them.</li>
          <li>Watch {link("https://www.uj.ac.za/admission-aid/late-enquiries/", "UJ's late enquiries page")}. The January dates aren't confirmed yet, and walk-ins aren't allowed.</li>
          <li>Still no place? Try the {link("https://www.cas.ac.za", "Central Application Service")} and TVET colleges.</li>
        </ol>
      </article>
      <article class="cg-card">
        <h3>I'm applying for 2028</h3>
        <ol class="cg-steps cg-steps-sm">
          <li>For 2027, many universities opened in March or April 2026. Start checking from March 2027.</li>
          <li>Compare the points, subjects and any extra tests for each course.</li>
          <li>Keep clear copies of your ID and latest results ready, plus a parent or guardian's details if asked.</li>
          <li>Apply to more than one place. Apply for funding and residence separately if you need to.</li>
        </ol>
      </article>
    </div>
    <p class="cg-after"><strong>First-year registration for 2027:</strong> {link("https://www.wits.ac.za/registration/registration-dates/", "Wits")} is online from 4 January to 5 February. {link("https://www.uj.ac.za/admission-aid/registration/", "UJ")} is from 12 January to 5 February, subject to the results date. Your offer may set an earlier deadline. For other universities, check their websites below.</p>
    <details class="cg-more-list"><summary>Find all 26 public universities by province</summary>
      <div class="cg-linkgrid">
{provinces(UNIVERSITIES)}
      </div>
    </details>
  </div>
</section>

<section id="tvet" class="cg-section">
  <div class="cg-wrap">
    <div class="section-label">Learn a trade</div>
    <h2 class="section-title">TVET <em>colleges</em></h2>
    <div class="divider"></div>
    <p class="cg-lead">Technical and Vocational Education and Training (TVET) colleges offer practical courses in areas such as engineering, business, hospitality and IT. Some courses don't need a full matric.</p>
    <ul class="cg-bullets">
      <li>Ask which campus offers your course and what marks you need.</li>
      <li>Ask whether there's still space for 2027. Some colleges have closed, while others may still have places.</li>
      <li>Ask how you'll get workplace experience, and what the course leads to.</li>
    </ul>
    <details class="cg-more-list"><summary>Find all 50 public TVET colleges by province</summary>
      <div class="cg-linkgrid">
{provinces(TVETS)}
      </div>
    </details>
  </div>
</section>

<section id="bursaries" class="cg-section cg-white">
  <div class="cg-wrap">
    <div class="section-label">Funding</div>
    <h2 class="section-title">Bursaries for <em>2027</em></h2>
    <div class="divider"></div>
    <p class="cg-lead">Read the conditions before you accept. Some bursaries ask you to work for the funder afterwards, or to repay the money if you stop studying.</p>
    <div class="cg-grid">
{bursary_cards}
    </div>
    <h3 class="cg-h3">Where else to look</h3>
    <ul class="cg-bullets">
      <li>The financial aid office at the university or college you've applied to. Ask about merit awards too.</li>
      <li>The {link("https://uct.ac.za/dsa/student-funding-administration/bursary-noticeboard", "UCT bursary noticeboard")}, which also lists outside funders.</li>
      <li>Your municipality, your provincial government and the SETA for your field.</li>
      <li>Large employers in the field you want to study.</li>
    </ul>
    <p class="cg-note">Last checked: {LAST_CHECKED}. Confirm the closing date with the funder. A real bursary shouldn't ask you to pay to apply.</p>
  </div>
</section>

<section class="cg-section">
  <div class="cg-wrap">
    <div id="options" class="cg-panel">
      <h2 class="cg-h2">My results weren't what I hoped for</h2>
      <p class="cg-lead">Take a day before you decide anything. Talk to someone you trust, then look at these options.</p>
      <div class="cg-grid cg-options">
        <div><h3>A mark looks wrong</h3><p>Apply for a re-check or re-mark on {link("https://www.eservices.gov.za/", "eServices")}. Ask your school whether your province also accepts paper forms.</p></div>
        <div><h3>I want to improve or complete a subject</h3><p>Ask your district office about the May/June exams and the Second Chance programme.</p></div>
        <div><h3>I don't have a place to study</h3><p>Contact the {link("https://www.cas.ac.za", "Central Application Service")}, or WhatsApp them on 081 308 4196. It has replaced CACH.</p></div>
        <div><h3>I'd rather learn by doing</h3><p>Look at <a href="#tvet">TVET colleges</a>, or find learnerships through our <a href="/opportunities/">opportunities board</a>.</p></div>
        <div><h3>I can't afford to study</h3><p>Applied to NSFAS? Track it on {link("https://my.nsfas.org.za/", "myNSFAS")}. Applications for 2027 closed on 31 October 2026, so if you missed it, look at <a href="#bursaries">bursaries</a> and ask about payment plans.</p></div>
        <div><h3>I need to talk it through</h3><p>Call the government's career advice helpline on <a href="tel:0869990123">086 999 0123</a>, weekdays 08:00 to 16:30.</p></div>
      </div>
    </div>
    <p class="cg-after"><strong>Before you pay anyone:</strong> check a private college with the Department of Higher Education on <a href="tel:0800872222">0800 872 222</a>, and look up the qualification on {link("https://allqs.saqa.org.za/search.php?cat=qual", "SAQA's website")}. Be careful of anyone who promises you a place in exchange for a fee.</p>
  </div>
</section>

{cta("Not sure which option <em>fits you?</em>", "Book a free 15-minute call and we'll talk through where you are and what to do next.",
     "/career-guidance/find-a-job/", "I'd rather find a job", WHATSAPP_SVG)}'''

    # ============================================================== FIND A JOB
    tools_links = [
        ("/learning-hub/job-readiness/", "Check how job-ready you are"),
        ("/free-tools/cv-builder/", "Build your CV"),
        ("/learning-hub/cv-check/", "Check your CV"),
        ("/free-tools/cover-letter/", "Write a cover letter"),
        ("/free-tools/interview-practice/", "Practise for an interview"),
        ("/opportunities/", "Find learnerships and youth programmes"),
    ]
    tools_html = "".join(f'<a href="{h}">{t} →</a>' for h, t in tools_links)
    employers_html = "\n".join(link_group(sector, links) for sector, links in EMPLOYERS)

    pages["find_a_job"] = f'''<div class="page-header">
  <div class="section-label">Career Guidance · Find a Job</div>
  <h1>Find a job that fits <em>where you are now.</em></h1>
  <p>Whether it's your first job or your next one, choose a direction, get your CV ready and apply on company websites.</p>
</div>
{subnav("/career-guidance/find-a-job/")}

<section class="cg-section cg-white">
  <div class="cg-wrap cg-two">
    <div id="starting">
      <h2 class="cg-h2">Start with what you have</h2>
      <p class="cg-lead">"No experience" is rarely the full picture. Projects, volunteering, church, part-time work and helping in a family business all count.</p>
      <ol class="cg-steps">
        <li>Choose one or two types of role, not twenty.</li>
        <li>Read five job ads and write down what they all ask for.</li>
        <li>Match each point to something you've really done.</li>
        <li>Build your CV around those matches, then practise saying them out loud.</li>
      </ol>
    </div>
    <div>
      <h2 class="cg-h2">Get ready to apply</h2>
      <p class="cg-lead">These Flow Corner tools are free, and you don't need to sign up.</p>
      <div class="cg-toollist">{tools_html}</div>
    </div>
  </div>
</section>

<section id="employers" class="cg-section">
  <div class="cg-wrap">
    <div class="section-label">Company careers pages</div>
    <h2 class="section-title">Find jobs on <em>company websites</em></h2>
    <div class="divider"></div>
    <p class="cg-lead">These employers list jobs or explain how to apply on their own careers pages. Pick a few that suit you, create a profile and check back every week.</p>
    <div class="cg-linkgrid cg-sectors">
{employers_html}
    </div>
    <div class="cg-panel cg-warning"><strong>Never pay to apply for a job.</strong> If you see a vacancy on WhatsApp or social media, check that it's also on the company's own website before you send your ID or CV.</div>
    <p class="cg-note">Links last checked: {LAST_CHECKED}. A link here doesn't mean the company is hiring today, and Flow Corner isn't recruiting for these employers.</p>
  </div>
</section>

{cta("Applying but <em>hearing nothing back?</em>", "Book a free 15-minute call and we'll work out where you're getting stuck.",
     "/services/", "See CV and LinkedIn services", WHATSAPP_SVG)}'''

    return pages
