"""Edit the data below, then run: python3 build.py  (rewrites index.html)."""
from html import escape
from pathlib import Path

MEDIUM = "https://medium.com/"
AIM = "https://analyticsindiamag.com/"
NCERT = "https://www.ncert.nic.in/textbook.php?"


def a(text, url):
    return f'<a href="{escape(url)}" target="_blank" rel="noopener">{escape(text)}</a>' if url else escape(text)


def section(sid, title, body):
    return f'<section id="{sid}"><h2>{title}</h2>{body}</section>'


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def entry(title, org, date, points=()):
    return (f'<article><div class="row"><h3>{title}</h3><span class="date">{date}</span></div>'
            f'<p class="org">{org}</p>{ul(escape(p) for p in points) if points else ""}</article>')


experience = [
    ("Teaching Assistant, Biomechanics", "School of Physical Education, Sport and Exercise Sciences, University of Otago, New Zealand", "Jul 2026 – Nov 2026", []),
    ("Research Assistant, ORCHID Project", "School of Physical Education, Sport and Exercise Sciences, University of Otago, New Zealand", "Jan 2026 – Jun 2026", [
        "Worked on the ORCHID study of head acceleration events in community rugby, measured with instrumented mouthguards."]),
    ("Senior Consultant, National Curriculum Framework", "Ministry of Education, Government of India", "Oct 2024 – Jan 2026", [
        "Member of the Curricular Area Group (Health, Wellness, Physical Education and Sports) implementing NCF-SE 2023, aligned with NEP 2020.",
        "Developed syllabi, textbooks and digital learning resources for Physical Education and Well-being, Grades 3–12.",
        "Applied computer vision models to the evaluation of yoga asanas in schools."]),
    ("CAG Member, NSTC: Health, Wellness, Physical Education and Sports", "National Council of Educational Research and Training", "Nov 2023 – Present", [
        "Physical Education, Wellness and Yoga syllabus development for Classes I–XII under NEP 2020."]),
    ("Project Manager", "Center of Excellence in Sports Science &amp; Analytics, IIT Madras · Chennai", "Aug 2023 – Oct 2024", [
        "Performance modelling in archery using physiological, anthropometric, biomechanical, psychological and real-time movement data.",
        "Built physics-informed machine learning models to predict calf muscle fatigue from EMG and IMU features."]),
    ("Project Head, Talent Scouting (Delhi Sports University)", "SixS Sports Business Solution · Delhi", "Apr 2023 – Jul 2023", [
        "Led a team of 50 on talent scouting across India.",
        "Developed an algorithm to compare and rank candidates, with web and app tools to support scouting."]),
    ("Head Physiotherapist", "Bengal Warrior, Pro Kabaddi League", "Oct 2021 – Feb 2022", [
        "On-field injury management, movement screening, prehabilitation and return-to-sport assessment."]),
    ("Sports Physiotherapist, National Swimming", "Centre for Sports Science · Bengaluru", "2021", [
        "Injury prevention, musculoskeletal screening, performance assessment and rehabilitation."]),
    ("Centre Head", "Centre for Sports Science (with DYES, Govt. of Karnataka) and SixS · Bengaluru", "Feb 2020 – Jul 2023", [
        "Ran day-to-day operations and worked as physiotherapist and sports scientist across swimming, cricket, badminton, climbing, tennis and football.",
        "Developed an athlete monitoring system with Django and React.",
        "Built predictive and clustering models for grass-roots talent identification."]),
]

projects = [
    ("My Sports OS", "https://mysportsos.com/", "Developed a family of five sports apps, from athlete monitoring to hiring.", "Web · iOS · Android"),
    ("Kabaddi Pro", "https://kabaddipro.in/", "React + Vite platform for player performance analysis, with event-based video playback, heatmaps and live dashboards.", "React · Vite"),
    ("Yoga Pose Evaluation", "", "Scores 12 asanas against National Yoga Olympiad 2025 criteria using body landmarks; optimised for edge devices.", "TensorFlow · MediaPipe"),
    ("Athlete Monitoring System", "", "Web and mobile platform for performance, training load, medical records and injury-risk dashboards.", "Django · React · React Native"),
    ("Sports Talent Identification Protocol (STIP)", "", "Talent scouting software with motor ability tests, sport-specific tests, heats and candidate ranking.", "Full stack"),
    ("Sports Talent Identification, Karnataka", "", "Led a data-driven grass-roots programme across Karnataka's districts for the state government.", "ETL · EDA · ML · Tableau"),
    ("Social Media Analytics (Capstone)", "", "Exploratory analysis, clustering and prediction.", "Python · Ensembles · Neural networks"),
    ("Diet Prediction", "", "Classification model that suggests diets for rural Karnataka from basic body measurements.", "Machine learning"),
]

# shown inside the My Sports OS card
sports_os_apps = [
    ("MySportsOS", "https://mysportsos.com/", "Athlete monitoring, video analysis and team management for coaches and clubs"),
    ("FitID", "https://fitid.mysportsos.com/", "Phone-based tests of strength, endurance, power, balance, reaction and running"),
    ("Analyze", "https://analyze.mysportsos.com/", "AI video coaching for cricket and badminton"),
    ("Hire", "https://hire.mysportsos.com/", "Sports science jobs and hiring with role-specific assessments"),
    ("Connect", "https://connect.mysportsos.com/", "Find and book local sports grounds"),
]

papers = [
    ("Published in journals", [
        ("Formulation of Sports Talent Identification Framework", "https://recentscientific.com/formulation-framework-sports-talent-identification", "Pathak, S. K., Subramanyam, A., & Philip, B. · International Journal of Recent Scientific Research"),
        ("Cardiovascular Fitness, Sleep Quality, Depression, Fatigue and Quality of Life with respect to Glycated Hemoglobin in Type 2 Diabetes", "https://karger.com/ijd/article/25/3-4/155/175788/Analysis-of-Cardiovascular-Fitness-Sleep-Quality", "Pathak, S., & Shenoy, S. · 2019 · International Journal of Diabetes and Metabolism"),
    ]),
    ("Book chapter", [
        ("Temporal Features and Performance in Compound Archery: A Sweet Spot Analysis", "https://www.cambridgescholars.com/product/978-1-0364-8991-5/", "Pathak, S., Sudarsanam, N., & Majumdar, P. · In Advances in Sports Engineering and Computational Modelling, Cambridge Scholars Publishing, December 2026, p. 497"),
    ]),
    ("Conference papers", [
        ("Neck plyometrics improve rate of force development (RFD) in schoolgirl rugby players", "", "Pathak, S., Connor, M., & Bussey, M. · Peer reviewed · Proceedings of the Sport and Exercise Science New Zealand (SESNZ) Annual Conference, Hamilton, New Zealand, 2026"),
        ("Temporal Dynamics and Performance in Recurve Archery: A Statistical Analysis of Elite Archers", "", "Accepted for presentation, ICSE 2025, New Delhi"),
        ("Development of a Sport Science Scoring System: Integrating Decision-Making Models for Performance and Injury Analysis", "", "Accepted for presentation, ICSE 2025, New Delhi"),
    ]),
]

magazine_articles = [
    ("Machine Learning Approach in Fantasy Sports: Cricket", AIM + "machine-learning-approach-in-fantasy-sports-cricket/"),
    ("Prediction of Anterior Cruciate Ligament Injury Using Machine Learning", ""),
    ("A Primer to Using Data Science in Sports", AIM + "a-primer-to-using-data-science-in-sports/"),
]

books = [
    ("Khel Yoga III (Grade 3)", NCERT + "ceky1=0-7", "Textbook Development Team · ISBN 978-93-5292-864-4"),
    ("Khel Yoga IV (Grade 4)", NCERT + "deky1=0-3", "Reviewer · ISBN 978-93-5729-022-7"),
    ("Khel Yoga V (Grade 5)", "", "Textbook Development Team · ISBN 978-93-5729-028-9"),
    ("Khel Yatra VI (Grade 6)", NCERT + "feky1=0-5", "Textbook Development Team · ISBN 978-93-5292-915-3"),
    ("Khel Yatra VII (Grade 7)", NCERT + "geky1=0-6", "Textbook Development Team · ISBN 978-93-5729-760-8"),
    ("Khel Yatra VIII (Grade 8)", "", "Textbook Development Team · ISBN 978-93-5729-520-8"),
    ("Khel Praveen (Grade 9)", "https://ncert.nic.in/textbook/pdf/iehp1ps.pdf", "Textbook Development Team · ISBN 978-93-5729-372-3"),
    ("Why and How Do Numbers Matter in Sports?", "", "Author · under development"),
]

blogs = [
    ("Kalman Filter in Sport Science", "https://swetankpathak.medium.com/kalman-filter-in-sport-science-3df199d10d5b"),
    ("Fuzzy Logic in Sports Science", MEDIUM + "@swetankpathak/fuzzy-logic-in-sports-science-30d6a9ac6237"),
    ("Biomechanics: a great example of cohesiveness", MEDIUM + "redefining-sport-science/biomechanics-a-great-example-of-cohesiveness-db5b9fba79c4"),
    ("It's All About Time: Survival Analysis, Injury Perspective", "https://swetankpathak.medium.com/its-all-about-time-survival-analysis-part-a-injury-perspective-c7ca818575d4"),
    ("Profiling and Benchmarking in Sports", MEDIUM + "redefining-sport-science/profiling-and-benchmarking-in-sports-b3fc64a98152"),
    ("Load: A Simple Word with Complex Implications", MEDIUM + "redefining-sport-science/load-a-simple-word-with-complex-implications-in-sports-science-bc37f7be2141"),
    ("Math Behind Sports to Understand MVP", MEDIUM + "redefining-sport-science/math-behind-sports-to-understand-mvp-in-sports-741e277feea4"),
    ("AI and ML to Prevent Injury and Enhance Performance", MEDIUM + "@swetankpathak/artificial-intelligence-and-machine-learning-to-prevent-injury-and-enhance-performance-in-sports-33f61615abc6"),
    ("When Mathematics Meets Bio-Science", MEDIUM + "mlearning-ai/when-mathematics-meets-bio-science-data-science-implication-d63da43335c6"),
    ("Time is Money: Time Complexity Decoding", MEDIUM + "nerd-for-tech/time-is-money-data-science-time-complexity-decoding-52c189ab3c47"),
    ("AI-Driven and Internet of Things in Sports", MEDIUM + "analytics-vidhya/artificial-intelligence-driven-and-internet-of-things-in-sports-d2be65243555"),
    ("Pythagoras Theorem in Cricket", MEDIUM + "analytics-vidhya/pythagoras-theorem-in-cricket-583b1cfce6c4"),
    ("Metrics Used in Sports Data Analytics", MEDIUM + "analytics-vidhya/metrics-used-in-sports-data-analytics-e3bbc749f924"),
    ("Anatomy of Cricket Analytics", MEDIUM + "analytics-vidhya/anatomy-of-cricket-analytics-e0438bbfe440"),
    ("Markov Chain Algorithm in Sports", MEDIUM + "analytics-vidhya/markov-chain-algorithm-in-sports-a54d086c155e"),
    ("Can We Choose a Sport? An End-to-End ML Process", MEDIUM + "analytics-vidhya/can-we-choose-sport-an-end-to-end-machine-learning-process-172989404eed"),
    ("AI and Machine Learning in Game", MEDIUM + "geekculture/artificial-intelligence-and-machine-learning-in-game-33ae7310e30a"),
    ("Story of a Data Scientist: Noah", MEDIUM + "nerd-for-tech/story-of-data-scientist-noah-799d6669b077"),
    ("Understanding Data Science in a Simpler Way", MEDIUM + "analytics-vidhya/understanding-data-science-in-a-simpler-way-ca6a7a0b1750"),
    ("Top 10 Python Functions to Automate Data Science Steps", "https://thehackweekly.com/top-10-python-functions-to-automate-the-steps-in-data-science/"),
]

skills = {
    "Physiotherapy & Sports Science": "Musculoskeletal screening, injury prevention, on-field management, rehabilitation, exercise physiology, sports psychology, anthropometry, nutrition, strength and conditioning",
    "Biomechanics": "Kinetics, kinematics, motion capture, Kinovea, force plate, EMG, IMU, gait analysis, LabVIEW",
    "Sports Technology": "VALD, Cosmed K5, Firstbeat, Hosand, Zephyr, Zebris and AMTI force platforms, Biodex, Noraxon, Kinetisense, Xsens",
    "Development": "Python, JavaScript, React, Next.js, React Native, Redux, Django, Flask, Heroku, AWS, Figma",
    "Data Science": "Supervised and unsupervised learning, neural networks, time series forecasting, NLP, hypothesis and A/B testing, Pandas, Seaborn, Matplotlib",
    "Data & Reporting": "SQL, PostgreSQL, MongoDB, Tableau, Power BI, Google Data Studio, SPSS, KNIME",
}

education = [
    ("PhD Student", "School of Physical Education, Sport and Exercise Sciences, University of Otago, New Zealand", "Feb 2026 – Present", [
        "Thesis topic: From Head Acceleration Events to Decision Support: Modelling Cumulative Head Impact Load.",
        "Research areas: concussion, biomechanics, AI and machine learning.",
        "Funded by the Brain Repair Project PhD Scholarship."]),
    ("Post Graduate Program, Data Science and Business Analytics", "The University of Texas at Austin, McCombs School of Business · 89.91%", "2020 – 2021"),
    ("Master of Physiotherapy (Sports)", "MYAS-GNDU, Guru Nanak Dev University, Amritsar · 8.85 CGPA", "2017 – 2019"),
    ("Bachelor of Physiotherapy", "National Institute for Locomotor Disabilities, Kolkata · 66.38%", "2012 – 2017"),
]

# line icons drawn as SVG, 24 x 24
ICONS = {
    "scholarship": '<path d="M12 4 2 9l10 5 10-5-10-5Z"/><path d="M6 11.2V16c0 1.4 2.7 3 6 3s6-1.6 6-3v-4.8"/><path d="M22 9v6"/>',
    "membership": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.8a3.5 3.5 0 0 1 0 6.4"/><path d="M18 14.6c2.1.8 3.5 2.7 3.5 5.4"/>',
    "award": '<path d="M7 4h10v6a5 5 0 0 1-10 0V4Z"/><path d="M7 6H3.5v1.5A3.5 3.5 0 0 0 7 11"/><path d="M17 6h3.5v1.5A3.5 3.5 0 0 1 17 11"/><path d="M12 15v5"/><path d="M8 20h8"/>',
}

honours = [
    ("scholarship", "2026", "Brain Repair Project PhD Scholarship", "University of Otago"),
    ("membership", "2023 – Present", "Member, National Syllabus and Teaching Learning Material Committee (NSTC)", "National Council of Educational Research and Training (NCERT), India"),
    ("award", "2019", "Third Position, Master in Physiotherapy (Sports)", "MYAS-GNDU, Department of Sports Science and Medicine, Guru Nanak Dev University, India"),
    ("award", "2017", "First Position, Bachelor of Physiotherapy", "National Institute for Locomotor Disabilities, India"),
    ("award", "", "Best Paper Award", "40th Annual Conference of the Indian Association of Sports Medicine"),
    ("award", "", "Winner, McDonald's Mini Hackathon", "Great Learning"),
]


def app_list():
    return '<ul class="apps">' + "".join(
        f"<li><strong>{a(t, u)}</strong><span>{escape(d)}</span></li>" for t, u, d in sports_os_apps) + "</ul>"


def cards(rows):
    return '<div class="grid">' + "".join(
        f'<article class="card"><h3>{a(t, u)}</h3><p>{escape(d)}</p>{app_list() if t == "My Sports OS" else ""}<div class="chips">{"".join(f"<span>{escape(x)}</span>" for x in s.split(" · "))}</div></article>'
        for t, u, d, s in rows) + "</div>"


def refs(rows):
    return ul(f'<strong>{a(t, u)}</strong><br><span class="org">{escape(m)}</span>' for t, u, m in rows)


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def start_of(date):
    first = date.split("–")[0].split()
    return (int(first[-1]), MONTHS.index(first[0]) + 1 if len(first) > 1 else 6)


def timeline():
    rows = [("Teaching" if e[0].startswith("Teaching") else "Work", e) for e in experience]
    rows += [("Education", e) for e in education]
    # education is listed by year only; these are the start months from the CV
    starts = {"2020 – 2021": (2020, 6), "2017 – 2019": (2017, 7), "2012 – 2017": (2012, 8)}
    rows.append(("Teaching", ("Mentor and Teacher, Sports Analytics", "Online classes: curriculum, lectures, projects and assessment", "Mar 2023 – Jun 2024", ())))
    rows.sort(key=lambda r: starts.get(r[1][2]) or start_of(r[1][2]), reverse=True)
    out = []
    for kind, e in rows:
        y = (starts.get(e[2]) or start_of(e[2]))[0]
        now = "Present" in e[2]
        label = kind + (" · Now" if now else "")
        card = entry(*e).replace("<article>", f'<article><p class="kind">{label}</p>', 1)
        out.append(f'<li class="stop {kind.lower()}{" now" if now else ""}" data-year="{y}"><span class="yr">{y}</span>{card}</li>')
    buttons = "".join(f'<button type="button" data-kind="{k}" aria-pressed="{str(k == "all").lower()}">{n}</button>'
                      for k, n in [("all", "All"), ("work", "Work"), ("education", "Education"), ("teaching", "Teaching")])
    return f'<div class="controls"><div class="filters">{buttons}</div><div class="arrows"><button type="button" id="prev" aria-label="Newer entries">←</button><button type="button" id="next" aria-label="Older entries">→</button></div></div><div class="track-wrap" data-start="true"><div class="track" tabindex="0" role="region" aria-label="Timeline, newest first"><ol class="timeline">{"".join(out)}</ol></div></div>'


stats = "".join(f"<div><b>{n}</b><span>{t}</span></div>" for n, t in [
    ("9+", "years in sports science"), ("5+", "years in data science"),
    ("7", "NCERT textbooks"), (str(len(blogs)), "blog posts")])


body = "".join([
    section("about", "About", '<div class="prose">' + "".join(f"<p>{escape(t)}</p>" for t in [
        "PhD student at the School of Physical Education, Sport and Exercise Sciences, University of Otago, New Zealand, modelling cumulative head impact load in relation to concussion.",
        "Sports physiotherapist and sports scientist with 9+ years in rehabilitation, injury prevention, assessment and biomechanics.",
        "Data scientist with 5+ years, building models that predict human performance and health outcomes.",
        "Full stack developer with 2+ years in React, React Native, Python and Django."]) + f'</div><div class="stats">{stats}</div>'),
    section("timeline", "Timeline", timeline()),
    section("projects", "Projects", cards(projects)),
    section("papers", "Research Papers", "".join(
        f'<h3 class="sub">{escape(t)}</h3><div class="list">{refs(rows)}</div>' for t, rows in papers)),
    section("books", "Books", '<div class="list two">' + refs(books) + "</div>"),
    section("skills", "Skills", '<div class="grid">' + "".join(f'<div class="card"><h3>{escape(k)}</h3><div class="chips">' + "".join(f"<span>{escape(x[0].upper() + x[1:])}</span>" for x in v.split(", ")) + "</div></div>" for k, v in skills.items()) + "</div>"),
    section("awards", "Honours &amp; Memberships", ul(
        f'<span class="icon"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg></span>' + (f'<span class="date">{y}</span>' if y else "")
        + f'<strong>{escape(t)}</strong><span class="org">{escape(o)}</span>' for i, y, t, o in honours)),
    section("podcast", "Podcast", f'<p>{a("Sports Weekly on Spotify", "https://open.spotify.com/show/64zW39Y6qn5hjABTtRHlN2")}: a podcast on sports science, medicine, biomechanics and AI in sport.</p>'),
    section("writing", "Articles &amp; Blogs", '<input id="search" type="search" placeholder="Search articles and blogs" aria-label="Search articles and blogs">' + "".join(
        f'<div class="group"><h3 class="sub">{t}</h3><ul class="cols">' + "".join(f"<li>{a(n, u)}</li>" for n, u in rows) + "</ul></div>"
        for t, rows in [("Magazine articles · Analytics India Magazine", magazine_articles), ("Blog posts · mostly on Medium", blogs)])),
])

nav = "".join(f'<a href="#{i}">{n}</a>' for i, n in [
    ("about", "About"), ("timeline", "Timeline"), ("projects", "Projects"), ("papers", "Papers"),
    ("books", "Books"), ("skills", "Skills"), ("awards", "Honours"), ("writing", "Articles &amp; Blogs")])

contact = "".join(f"<li>{a(t, u)}</li>" for t, u in [
    ("Email", "mailto:swetankpathak@gmail.com"),
    ("LinkedIn", "https://www.linkedin.com/in/swetank-pathak-67826511b/"),
    ("Medium", "https://swetankpathak.medium.com/"),
    ("Portfolio", "https://eportfolio.greatlearning.in/swetank-kumar-pathak"),
    ("Sports Weekly", "https://open.spotify.com/show/64zW39Y6qn5hjABTtRHlN2"),
])

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Swetank Kumar Pathak | Sports Scientist and Data Scientist</title>
<meta name="description" content="PhD student at the University of Otago. Sports scientist, sports physiotherapist, full stack developer and data scientist.">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Sora:wght@600;700&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="shell">
<aside class="side">
<img class="avatar" src="photo.jpg" alt="Swetank Kumar Pathak" width="112" height="112">
<h1>Swetank Kumar Pathak</h1>
<p class="role">PhD Student, School of Physical Education, Sport and Exercise Sciences, University of Otago</p>
<p class="lead">Sports scientist and physiotherapist researching concussion, biomechanics and AI. My PhD models cumulative head impact load, from head acceleration events to decision support.</p>
<nav aria-label="Sections">{nav}</nav>
<ul class="contact">{contact}</ul>
<button class="pdf" id="pdf" type="button"><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0l-4-4m4 4l4-4M5 21h14"/></svg>Save as PDF</button>
</aside>
<main>{body}<footer><p>Let's talk about sport, data and software: <a href="mailto:swetankpathak@gmail.com">swetankpathak@gmail.com</a></p><p>© Swetank Kumar Pathak</p></footer></main>
</div>
<script src="app.js"></script>
</body>
</html>
"""

Path(__file__).with_name("index.html").write_text(page, encoding="utf-8")
