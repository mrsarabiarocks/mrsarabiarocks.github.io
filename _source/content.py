# All site content lives here. Edit this file, then run build.py.
# img = cover file in /home/claude/site-assets/covers (without .webp); cv = short label for cards without a cover.
# kw = extra search words.

TC = "https://mrsarabiarocks.thrivecart.com/"
T = "https://www.teacherspayteachers.com/Product/"

def ig(code):
    return f"https://www.instagram.com/reel/{code}/"

SOCIALS = [
    ("instagram", "Instagram", "https://www.instagram.com/middle_teacher_syndrome/"),
    ("tiktok", "TikTok", "https://www.tiktok.com/@middle_teacher_syndrome"),
    ("linkedin", "LinkedIn", "https://www.linkedin.com/in/michaela-arabia-a662818b"),
    ("pinterest", "Pinterest", "https://www.pinterest.com/Middle_Teacher_Syndrome"),
]

BIO = "17 years in, and still teaching middle school ELA and history every single day. Tech and AI nerd, here to help you beat burnout. Everything on this page gets tested in my own classroom first!"

QUICK_LINKS = [
    ("Amazon Storefront", "All my classroom faves in one spot", "https://www.amazon.com/shop/middle_teacher_syndrome"),
    ("TPT Store", "Prefer TPT? I'm there too!", "https://www.teacherspayteachers.com/store/middle-teacher-syndrome"),
    ("Free Canva Templates", "Just copy, tweak, and teach", "https://mrsarabiarocks.my.canva.site/canva-templates"),
    ("Free AI Tools", "The ones you MUST try", "https://mrsarabiarocks.my.canva.site/mrs-arabia-rocks-ai-sites-to-try"),
    ("Free Claude Guide", "My free how-to for teachers", "/free-claude-guide/"),
]

BEST_SELLER = {
    "eyebrow": "My #1 best seller",
    "headline": "The PBL Google Drive",
    "body": "50+ full project based learning units and resources for grades 5 to 12, all in ONE growing Google Drive. Grab it once, and every new project I add is yours too. If you only get one thing from me, make it this one!",
    "stats": ["50+ full units and resources", "Grades 5 to 12", "Grows every year, and new additions are yours free"],
    "inside_doc": "https://docs.google.com/document/d/1lqK2REW80vdM4bStOoN_afZO_wwGnZWh9qSo5O2NOmc/edit?usp=drive_link",
    "tour_video": "https://drive.google.com/file/d/1QHhqmserRXeZ7XYPdSUtxJWYYHdGAVNk/view?usp=drive_link",
    "img": "pbl",
    "url": TC + "pbl-growing-drive/",
    "reel": ig("Ddq95n9D9z3"),
    # "This week in my classroom" reels showing Drive projects, most viewed first (Dec 21, 2026)
    "week_reels": [
        (ig("DcXX03jzBnl"), "First week: multiple intelligences", "26.9K views"),
        (ig("DdXyietTD6S"), "Internment Voices project", "6.8K views"),
        (ig("DfFtVrLgY0n"), "Tell-Tale Heart movie posters", "4.5K views"),
        (ig("Ddzil-Mzzsr"), "Prisoner of My Country found poems", "4.3K views"),
        (ig("DeA4eshRjbu"), "My low tech, PBL-ish week", "2.7K views"),
    ],
}

SPOTLIGHT = {
    "eyebrow": "The Poe Corner",
    "headline": "Lights off, highlighters out.",
    "body": "Spooky season is my FAVORITE time of year. We turn off the lights, grab the blacklight highlighters, and annotate Poe. Save this for next October, or bring the spooky any time your kids need a jolt!",
    "reel": ig("DeJ8tEED88J"),
    "reel_title": "Blacklight Poe annotating",
    "reels": [
        (ig("DeJ8tEED88J"), "Blacklight Poe annotating"),
        (ig("DePGTNdgsdF"), "Teaching one of Poe's hardest stories"),
    ],
    "gallery": [
        ("spooky-poe1848", "Edgar Allan Poe, 1848"),
        ("spooky-dore19", "The Raven, Gustave Dore, 1884"),
        ("spooky-clarke6", "Harry Clarke, 1919"),
        ("spooky-pg33", "The Raven, Gustave Dore, 1884"),
        ("spooky-clarke4", "Harry Clarke, 1919"),
    ],
    "buttons": [
        ("Get the Poe bundle", TC + "edgar-allan-poe-4-week-bundle/"),
        ("Shop my blacklight supplies", "https://urlgeni.us/amazon/ZcwVyW"),
    ],
}

OCT_FREE = {
    "eyebrow": "Free for October",
    "headline": "My spooky October slides, FREE",
    "body": "This is what my students walk into every morning in October. Grab the template in Canva, swap in your own agenda, and you're set for spooky season!",
    "img": "octslides",
    "canva": "https://www.canva.com/design/DAHZDBcRBsw/M_XPlRH7-y8cnv_jcPf0xg/view",
    "cs": "https://classroomscreen.com/app/p/2ebe788a-46ee-4408-b1d3-d8ddec46574d/0",
    "reel": ig("De7jZ6qyjQk"),
}

FAN_FAVORITE = {
    "eyebrow": "Fan favorite",
    "headline": "A WHOLE YEAR of agenda slides in minutes",
    "body": "Every day of the school year, already made and fully editable in Canva. Plus I show you how to make your own with Bulk Create. This is my most-loved video ever!",
    "img": "agenda",
    "url": TC + "180-daily-agenda-slides-canvabulkcreate/",
    "reel": ig("DbBoju3veLA"),
}

PRODUCTS = [
    # Spooky (spotlight)
    dict(s="spooky", t="Poe: The Raven Mini Unit", d="A full week of Raven plans, fully editable. Moody, creepy, and SO fun to teach.", u=TC + "edgar-allan-poe-the-raven-mini-unit/", r=ig("Ddy_SyTgYP_"), img="raven", kw="poe halloween october"),
    dict(s="spooky", t="Poe: The Tell-Tale Heart Mini Unit", d="A full week of Tell-Tale Heart plans, fully editable. Heart-pounding in the best way.", u=TC + "poe-tell-tale-heart/", img="telltale", audio="https://youtu.be/KnHFMAxACnM", audio_credit="Dramatic reading by G.M. Danielson, The Tale Master on YouTube", kw="poe halloween october audio free audio listen read aloud"),
    dict(s="spooky", t="Poe: The Fall of the House of Usher Mini Unit", d="A full week of Usher plans, fully editable. Watch my kids try to SELL the house!", u=TC + "poe-usher-mini-unit-fully-editable/", r=ig("DeE_B7VToyi"), img="usher", kw="poe halloween october"),
    dict(s="spooky", t="Poe: The Cask of Amontillado Mini Unit", d="Annotations, a plot diagram, and a project for Poe's sneakiest revenge story.", u="https://www.teacherspayteachers.com/Product/The-Cask-of-Amontillado-Mini-Unit-Poe-Annotations-Plot-Diagram-PBL-Project-10262608", tpt=True, img="cask", kw="poe halloween october amontillado"),
    dict(s="spooky", t="The Monkey's Paw: 5-Day Foreshadowing Unit", d="Five days of foreshadowing with a story that gives EVERYONE chills.", u=TC + "the-monkeys-paw-5-day-foreshadowing-unit/", r=ig("Ddw6W2JyEWH"), img="monkey", kw="short story halloween october"),
    dict(s="spooky", t="The Lottery: Meme and Lesson Activity", d="A creepy classic plus a meme assessment your students will actually want to do. And it's FREE!", u=TC + "the-lottery-meme--lesson-activity/", r=ig("DZk76x-vo-M"), img="lottery", free=True, kw="short story halloween meme free"),
    dict(s="spooky", t="Free Annotations Guide, Grades 5 to 12", d="Exactly how I teach annotating, step by step. Perfect before blacklight week!", u=TC + "annotations-guide-for-grades-5-12/", r=ig("DX-s1VWzEqv"), free=True, cv="Annotate!", kw="annotation free"),

    dict(s="spooky", t="FREE Poe Unit: 4 Weeks of Ideas", d="My whole month of Poe lesson ideas and plans, totally free. Start here!", u=T+"FREE-Edgar-Allan-Poe-Unit-4-Weeks-of-IDEAS-Lesson-Plans-10254735", tpt=True, free=True, img="tpt10254735", kw="poe halloween october free"),
    dict(s="spooky", t="FREE October Slides Template", d="My spooky season slide templates, totally free. Grab the Canva version and make it yours!", u="https://www.canva.com/design/DAHZDBcRBsw/M_XPlRH7-y8cnv_jcPf0xg/view", r=ig("De7jZ6qyjQk"), alt=None, free=True, img="octslides", kw="october fall halloween slides canva free spooky"),

    # ELA
    dict(s="ela", t="Edgar Allan Poe: 4-Week Bundle", d="ALL my Poe units in one bundle. A whole month of creepy, fully editable lessons.", u=TC + "edgar-allan-poe-4-week-bundle/", img="poebundle", kw="poe halloween october bundle"),
    dict(s="ela", t="The Outsiders Novel Study", d="Three weeks of The Outsiders, ready to teach. Stay gold!", u=TC + "outsiders-novel-study/", r=ig("DZBb8xAvJpS"), img="outsiders", kw="novel"),
    dict(s="ela", t="FREE There Will Come Soft Rains Annotations", d="Ray Bradbury's smart house story, written in 1950 and set in August 2026. Standards-aligned annotation pages, totally free!", u="https://drive.google.com/file/d/1CuyV5YSYOY7Dfu5ytJEcJgpHS5V0jo0T/view", r=ig("DdDHMZnBb5C"), rl="Watch my explainer video", alt=("https://www.instagram.com/p/DbtOimDlN5R/", "See why I teach it first"), img="softrains", kw="ray bradbury there will come soft rains short story annotations annotation science fiction sci-fi back to school free", free=True),
    dict(s="ela", t="Novel Choice Project", d="Works with ANY novel or short story. Students make a one-pager and a magazine-style character feature.", u=TC + "novel-choice-project-1-pager--character-feature/", img="novel", kw="one pager novel short story"),
    dict(s="ela", t="ELA Must-Read List", d="My go-to short stories and novels for middle school, all in one list.", u=TC + "ela-must-read-list-short-stories--novels/", r=ig("DdDHMZnBb5C"), cv="Must Reads", kw="books reading list"),

    dict(s="ela", t="Langston Hughes Mini Unit", d="Project based learning with \"Dreams\" and \"Harlem.\" Poetry they'll actually remember.", u=T+"Langston-Hughes-Mini-Unit-Project-Based-Learning-in-Poetry-Dreams-Harlem-11022227", tpt=True, img="tpt11022227", kw="poetry black history month harlem renaissance"),
    dict(s="ela", t="Maya Angelou: I Know Why the Caged Bird Sings", d="A full week of PBL activities with the excerpt. Annotations, art, and Socratic seminar.", u=T+"Maya-Angelou-Excerpt-from-I-Know-Why-The-Caged-Bird-Sings-PBL-Activities-10925165", tpt=True, img="tpt10925165", kw="black history month memoir"),
    dict(s="ela", t="The Lightning Thief Choice Project", d="A Percy Jackson themed choice project, fully editable.", u=T+"Editable-The-Lightning-Thief-Themed-Choice-Project-5616002", tpt=True, img="tpt5616002", kw="percy jackson novel choice"),

    # History
    dict(s="history", t="Dr. King Mini Unit", d="Lessons, readings, annotations, and art for MLK Day and beyond.", u=TC + "dr-king-mini-unit/", img="king", kw="mlk martin luther king january"),
    dict(s="history", t="Malcolm X Mini Unit", d="A ready-to-teach unit, perfect for Black History Month.", u=TC + "malcolm-x-mini-unit/", img="malcolm", kw="black history month february"),
    dict(s="history", t="KOBE Mini Unit", d="Poetry, art, and argument writing built around Kobe's \"Dear Basketball.\"", u=TC + "kobe-mini-unit/", img="kobe", kw="kobe bryant black history month"),

    dict(s="history", t="Black History Month Bundle", d="Malcolm X, Maya Angelou, Langston Hughes, and Kobe. Four weeks of lessons in one bundle!", u=T+"Black-History-Month-Bundle-Malcolm-X-Maya-Angelou-Langston-Hughes-Kobe-11024586", tpt=True, img="tpt11024586", kw="black history month february bundle"),
    dict(s="history", t="MLK and RFK's Speech", d="Dr. King through Robert F. Kennedy's speech the night he died. A full week of plans.", u=T+"Black-Excellence-Month-Martin-Luther-King-Jr-Robert-F-Kennedy-Speech-10841183", tpt=True, img="tpt10841183", kw="mlk martin luther king january rfk"),
    dict(s="history", t="Leaders of West Africa Choice Project", d="Students choose a West African ruler and build a project around them.", u=T+"Leaders-of-West-Africa-Choice-Project-15255445", tpt=True, img="tpt15255445", kw="africa mali mansa musa world history"),
    dict(s="history", t="Breaking Up With King George", d="Students write a breakup letter to King George III using real grievances from the Declaration of Independence. A 5-day mini unit for grades 7 to 9.", u=TC + "breaking-up-with-king-george/", img="kinggeorge", kw="declaration of independence american revolution king george breakup letter july 4th american history"),
    dict(s="history", t="French Revolution: SLAM Letter or MEME", d="Hamilton vs. Jefferson on the French Revolution. Students pick a side and SLAM it.", u=T+"The-French-Revolution-AHam-vs-TJeff-SLAM-Letter-MEME-10763118", tpt=True, img="tpt10763118", kw="hamilton jefferson american history"),
    dict(s="history", t="MYTHBUSTERS: Ancient Greece", d="Students bust (or confirm!) Greek myths using claim, evidence, reasoning.", u=T+"MYTHBUSTERS-Ancient-Greece-Edition-using-CER-5310535", tpt=True, img="tpt5310535", kw="greece cer pbl myths"),

    # Projects
    dict(s="projects", t="Project Based Learning Google Drive", d="My #1 best seller! 50+ full PBL units and resources for grades 5 to 12 in one growing Drive.", u=TC + "pbl-growing-drive/", img="pbl", best=True, doc="https://docs.google.com/document/d/1lqK2REW80vdM4bStOoN_afZO_wwGnZWh9qSo5O2NOmc/edit?usp=drive_link", tour="https://drive.google.com/file/d/1QHhqmserRXeZ7XYPdSUtxJWYYHdGAVNk/view?usp=drive_link", kw="pbl project based learning drive bundle best seller"),
    dict(s="projects", t="SGN: Some Good News Newscast", d="Students find the GOOD news and broadcast it in their own newscast. A 5-day media literacy project.", u=TC + "some-good-news-sgn-newscast-project/", img="sgn", kw="media literacy pbl"),

    dict(s="projects", t="Shark Tank Inventor Project", d="The editable version of my Shark Tank project. Students invent, pitch, and defend.", u=T+"Editable-SHARK-TANK-Inventor-Project-5381643", tpt=True, img="tpt5381643", kw="pbl shark tank invention"),

    # Classroom setup
    dict(s="setup", t="Teacher Toolkit Drive", d="Everything I use to run my classroom all year, in one Google Drive that keeps growing.", u=TC + "back-to-school-growing-drive/", r=ig("DZsWa_uDBBw"), img="bts", tour="https://drive.google.com/file/d/1rEnuz_vUuhykzUCSE13qe1e6TwAFw3R3/view?usp=drive_link", kw="back to school first week toolkit organization planning"),
    dict(s="setup", t="Back to School Syllabus", d="An editable syllabus that's ready for your first week.", u=TC + "back-to-school-syllabus/", img="syllabus", kw="back to school"),
    dict(s="setup", t="Back to School Brochure", d="A cute Canva brochure for meet the teacher and back to school night.", u=TC + "backtoschool-brochure/", img="brochure", kw="back to school parents canva"),
    dict(s="setup", t="Editable Upper Grade Classroom Decor", d="Decor made for middle and high school walls. No baby stuff!", u="https://www.teacherspayteachers.com/Product/EDITABLE-Upper-Grade-Classroom-Decor-Middle-Junior-High-High-School-9888991", tpt=True, img="decor", kw="decor posters"),
    dict(s="setup", t="Gen Alpha Slang Posters", d="Slang posters that get a laugh EVERY time. Your students will roast you, in the best way.", u="https://www.teacherspayteachers.com/Product/LIT-Gen-Alpha-Slang-Posters-for-Middle-Junior-High-Classrooms-11945525", tpt=True, img="slang", kw="decor posters slang"),

    dict(s="setup", t="December Agenda and Riddle Slides", d="Morning slides with a riddle a day to get you to winter break.", u=T+"December-Daily-Agenda-Riddle-Slides-Editable-Canva-Google-Slides-14954927", tpt=True, img="tpt14954927", kw="december winter agenda slides riddles"),
    dict(s="setup", t="American History Classroom Posters", d="A history poster set plus my guide to making your own with AI.", u=T+"American-History-Classroom-Poster-Set-AI-Poster-Creation-Guide-17154210", tpt=True, img="tpt17154210", kw="decor posters history ai"),
    dict(s="setup", t="Editable Composition Notebook Tabs", d="Tabs for interactive notebooks. Organized notebooks all year!", u=T+"EDITABLE-Composition-Notebook-Tabs-4806109", tpt=True, img="tpt4806109", kw="interactive notebook inb tabs"),

    # For the teacher
    dict(s="teacher", t="Annotation Unlocked", d="Build annotation packets for ANY text, any grade, in about 10 minutes with AI.", u=TC + "annotation-unlocked/", r=ig("DYD6ujaTbQF"), img="annotunlock", kw="ai annotation"),
    dict(s="teacher", t="Interactive Notebooks Unlocked", d="How to launch, grade, and create interactive notebooks with AI tools.", u=TC + "interactive-notebooks-unlocked/", r=ig("DaQbqbBBCoc"), img="inb", kw="ai inb interactive notebook"),
    dict(s="teacher", t="Hot Takes: AI and Canva Magic", d="My beginner's guide to Bulk Create. Make a year of slides while your coffee is still hot.", u=TC + "guide-bulk-creation-for-teachers/", r=ig("DbYdTMAE6j0"), img="hottakes", kw="canva bulk create ai"),
    dict(s="teacher", t="How to Master AI as a Teacher", d="A step-by-step PDF with the tools and templates I actually use.", u=TC + "how-to-master-ai-pdf/", img="masterai", kw="ai guide"),
    dict(s="teacher", t="Gemini, ChatGPT and Canva Coding Prompts", d="The prompts I can't live without. Copy, paste, done.", u=TC + "geminichatgptcanva-prompts/", img="prompts", kw="ai canva code chatgpt gemini"),
    dict(s="teacher", t="PBL Backwards Planning with Claude", d="Start with the final project and let Claude help you plan backwards.", u=TC + "pbl-backwards-planning-with-claude/", r=ig("DZdWKfXh55X"), img="pblclaude", kw="ai pbl claude"),
    dict(s="teacher", t="Digital Lesson Planner", d="Plan lessons and track accommodations and behavior, all in one place.", u=TC + "ai--digital-tools/", img="planner", kw="planner accommodations behavior google"),
    dict(s="teacher", t="How I Use Claude to Run My Business", d="24 shortcuts for making content, selling your stuff, pitching brands, and keeping it all straight. For teachers, creators, and anyone with something to sell.", u=TC + "using-claude-to-run-a-teacher-business/", r=ig("Dd-vBqSTP80"), img="claudebusiness", kw="ai claude business sell content brand deals creator pricing"),
    dict(s="teacher", t="AI and Digital Tools Masterclass", d="My self-paced PD with video tutorials and templates. This is what teacher PD should look like!", u=TC + "aidigital-tools-pd-self-paced/", r=ig("DZsWa_uDBBw"), cv="AI Masterclass", kw="ai pd professional development"),

    # Free
    dict(s="free", t="PBL Prompt Guide", d="AI prompts to plan project based learning fast.", u=TC + "pblpromptguide/", img="pblprompt", kw="ai pbl"),
    dict(s="free", t="Teacher Tools Cheat Sheet", d="The AI tools I tell EVERY teacher to try.", u=TC + "aitoolscheatsheet/", r=ig("DWecIERE0nd"), img="cheat", kw="ai tools"),
    dict(s="free", t="Shark Tank Project", d="Students invent a product and pitch it to the sharks.", u=TC + "free-shark-tank/", cv="Shark Tank", kw="pbl project"),
    dict(s="free", t="Lesson Plan and Sub Plan Template", d="Google Docs. Make a copy and go!", u="https://docs.google.com/document/d/13rkhzs4WCBjGETf5Nv78dnA3HotOSnOS/copy", img="subplan", kw="sub plans lesson plan"),
    dict(s="free", t="AI Prompt-Writing Guide", d="How to write prompts that actually get you what you want.", u="https://drive.google.com/file/d/1CODjXRAXyXIi6JX2XMr4RQbC8eN5IM1Y/view", cv="Prompt Guide", kw="ai prompts"),
    dict(s="free", t="October Slides Template", d="My spooky season slide templates in Canva. Make a copy and make them yours!", u="https://www.canva.com/design/DAHZDBcRBsw/M_XPlRH7-y8cnv_jcPf0xg/view", r=ig("De7jZ6qyjQk"), alt=None, img="octslides", kw="october fall halloween slides canva spooky"),
    dict(s="free", t="There Will Come Soft Rains Annotations", d="Ray Bradbury's smart house story, set in August 2026. Standards-aligned annotation pages.", u="https://drive.google.com/file/d/1CuyV5YSYOY7Dfu5ytJEcJgpHS5V0jo0T/view", r=ig("DdDHMZnBb5C"), rl="Watch my explainer video", alt=("https://www.instagram.com/p/DbtOimDlN5R/", "See why I teach it first"), img="softrains", kw="ray bradbury there will come soft rains short story annotations annotation science fiction sci-fi back to school free"),
    dict(s="free", t="Daily Agenda Slides Template", d="Canva and Google Slides versions.", u="https://www.canva.com/design/DAGJc8K9FtU/rATziqhGmq4r6ZImHRCEsQ/view", img="agendafree", kw="agenda slides canva"),
    dict(s="free", t="Yearly Scope and Sequence Template", d="Map out your whole year in Google Slides.", u="https://docs.google.com/presentation/d/1XFMfXqxMUnQBuGOmCGB_qu6waSAjQ1uWiGI1whN5YqQ/edit", img="scope", kw="planning year"),
    dict(s="free", t="Socratic Seminar Guide", d="My rules and setup for discussions students actually lead.", u="https://drive.google.com/file/d/1-BM_l4P1ayUyQhdX1724t49aSVDyhk2C/view", img="socratic", kw="discussion"),
    dict(s="free", t="Name Tag Template", d="An editable Canva name tag for the first week.", u="https://www.canva.com/design/DAGI-xmdHdg/SLEHcUfRe4r9NGDSqUGr-w/view", img="nametag", kw="back to school canva"),
    dict(s="free", t="Hot Takes First Day Activity", d="An agree or disagree icebreaker that gets EVERYONE talking.", u="https://www.canva.com/design/DAGKxAy270c/oxtsgBim61xrBSggWuitOQ/view", img="hottakes1", kw="back to school icebreaker canva"),
    dict(s="free", t="Morning Classroom Board", d="Make a copy of my morning board setup.", u="https://classroomscreen.com/app/p/3949e989-50a8-4b9d-9cff-0db1f1eb4811/0", cv="Morning Classroom Board", kw="morning"),
    dict(s="free", t="How To Survive", d="A fun end-of-year activity where students write the survival guide.", u="https://drive.google.com/file/d/1IHXOlqylyBcKKFE0Psk6x5Q23kFbv-Gv/view", img="survive", kw="end of year"),
    dict(s="free", t="Indigenous Peoples Day Lesson", d="A primary source discussion lesson. Perfect for October!", u=T+"Indigenous-Peoples-Day-Primary-Source-Document-Discussion-Lesson-7327280", tpt=True, img="tpt7327280", kw="october history primary source"),
    dict(s="free", t="Figurative Language in Music", d="An art assessment where students find figurative language in songs.", u=T+"Figurative-Language-in-MUSIC-ART-Assessment-9746836", tpt=True, img="tpt9746836", kw="figurative language music"),
    dict(s="free", t="Caged Bird Annotations and Art", d="Maya Angelou annotations plus an art assessment.", u=T+"Maya-Angelou-I-Know-Why-The-Caged-Bird-Sings-Annotations-Art-Assessment-5165983", tpt=True, img="tpt5165983", kw="maya angelou annotation"),
    dict(s="free", t="RFK's Speech on Dr. King", d="Annotations and a graphic organizer for RFK's speech.", u=T+"On-the-Death-of-Martin-Luther-King-Jr-RFKs-Speech-6438557", tpt=True, img="tpt6438557", kw="mlk rfk speech january"),
    dict(s="free", t="Most Likely To Awards", d="Peer-voted digital awards with Google Forms. End of year GOLD.", u=T+"Most-Likely-To-Digital-Awards-Created-by-Peers-through-Google-Forms-5528821", tpt=True, img="tpt5528821", kw="end of year awards"),
    dict(s="free", t="Inspirational Quote Posters", d="Quote posters for your classroom walls.", u=T+"Inspirational-Quote-Posters-4782479", tpt=True, img="tpt4782479", kw="decor posters"),
    dict(s="free", t="Step Up to Writing Organizer", d="An 8 to 11 sentence paragraph organizer and rubric.", u=T+"Step-Up-To-Writing-8-11-Sentence-Graphic-Organizer-Rubric-4068940", tpt=True, img="tpt4068940", kw="writing paragraph organizer"),
]

REVIEWS = [
    ("I purchased this Google Drive last week. I am a 5-6 GT teacher. I started the multiple intelligences with my 5th graders and the There Will Come Soft Rains with my 6th graders... these resources are AMAZING. The annotation pages and prompts are truly exactly what I need. Best money I have ever spent on TPT... thank you! Can't wait to explore more!", "Emma B.", "Growing PBL Google Drive", TC + "pbl-growing-drive/"),
    ("A perfect mini-unit when I needed it in a pinch. Kids were engaged and I loved it too.", "Sandy H.", "The Raven Mini Unit", "@Poe: The Raven Mini Unit"),
    ("I will use this every year from now on! My students love getting the chance to be creative and this was the perfect way to end our year!", "McKenzie S.", "Novel Choice Project", "@Novel Choice Project"),
    ("This resource was easy to use and well-organized. My students were engaged and clearly understood the lesson objectives. It saved me a lot of prep time and aligned well with what I needed to teach. I would definitely recommend this to other teachers!", "Schooling with a side of Sarcasm", "The Tell-Tale Heart Mini Unit", "@Poe: The Tell-Tale Heart Mini Unit"),
    ("This is everything you need and more to model and teach effective poem analysis.", "Samantha N.", "Langston Hughes Mini Unit", "@Langston Hughes Mini Unit"),
    ("A great resource to engage students. They learned about Kobe and how he pushed himself to be better. Thank you.", "Denise P.", "KOBE Mini Unit", "@KOBE Mini Unit"),
    ("This resource is well-designed, easy to use, and a valuable addition to any teacher's toolkit.", "Kim D.", "Teacher Toolkit Drive", "@Teacher Toolkit Drive"),
    ("This is an amazing idea! Many things on drive that are useful.", "Alva M.", "Growing PBL Google Drive", TC + "pbl-growing-drive/"),
]

SHOP_GROUPS = [
    ("ela", "ELA Units"),
    ("history", "History Mini Units"),
    ("projects", "Projects"),
    ("setup", "Classroom Setup"),
]

ABOUT = [
    "I've been teaching middle school ELA and American History for 17 years, and I still love it (most days!).",
    "I started making my own resources because I wanted lessons that actually hook middle schoolers, and tech tricks that get me out of school before dark. Now I share all of it with you.",
    "Come say hi on Instagram or TikTok. I post what's really happening in my classroom!",
]

# Real folder names from the Drives (for the "what's inside" previews)
PBL_INSIDE = [
    "1. START HERE",
    "2. Novel & Short Story Annotations & Units",
    "3. Edgar Allan Poe Collection",
    "4. Choice Projects (Any Text)",
    "5. Black Excellence Month & Womens History Month",
    "6. Other Subjects (History & Science)",
    "7. Guides & AI Help",
    "8. Seasonal Slides & Bonuses",
    "9. Interactive Notebooks",
]
BTS_INSIDE = [
    "1. Start Here",
    "Agenda & Daily Slides",
    "Planning Templates",
    "Reading & Annotation",
    "Ice Breakers & Activities",
    "Classroom Setup & Decor",
    "AI Tools & Guides",
]

CLAUDE_SITE = {
    "eyebrow": "Free for teachers",
    "headline": "New to Claude? Start here!",
    "body": "My Free Claude Guide walks you through it step by step, with the exact prompts I use to plan faster, differentiate without losing my mind, and get my evenings back. Beginner friendly, with an advanced level when you're ready.",
    "url": "/free-claude-guide/",
}

# Name for the Back to School Growing Drive on the site (ThriveCart link stays the same)
TOOLKIT_NAME = "Teacher Toolkit Drive"

CLAUDE_FEATURE = {
    "eyebrow": "My Claude teacher assistant",
    "headline": "The Teacher Helper Project",
    "body": "Drop this guide into Claude and it works the way I work. Just name a shortcut, answer a few quick questions, and Claude builds it for YOUR class.",
    "stats": ["47 ready-to-go shortcuts", "Beginner to advanced, all in one PDF", "Your download link always has the newest version"],
    "img": "free-claude-guide/img/teacher-helper-cover.jpg",
    "url": TC + "claude-guide-the-teacher-helper-project/",
    "free": "/free-claude-guide/",
    "reel": ig("Desvw-WTv6l"),
}

# Dec 2026: Claude for Teachers section (below the Drives, not at the top)
CLAUDE_SHOP = {
    "eyebrow": "Built with Claude, tested in my classroom",
    "headline": "Claude for Teachers",
    "sub": "Four things I made with Claude and use EVERY week. Each one is a one-time $27, and you can add a second one at checkout for $24.",
    "addon_title": "How the add-on works",
    "addon": [
        "Every checkout has a box near the bottom that adds one more guide for $24 instead of $27.",
        "After you pay, your download link (plus the add-on's link if you checked it) is right on the thank-you page and in your receipt email.",
        "No coupon codes to hunt for. The add-on is the deal.",
    ],
}

CLAUDE_PRODUCTS = [
    dict(
        t="My Daily Board",
        price="$27 one time",
        hook="I stopped paying a yearly subscription for my morning board... and built my own in Claude instead.",
        d="It's the cork board I put on my projector every morning. Kids walk in, look up, and know EXACTLY what to do.",
        bullets=[
            "Countdown timer with a picture reveal",
            "Noise meter and voice levels",
            "A new attendance question every day",
            "Start Here card, name picker, group maker",
            "17 tools you pin or take off in one tap, plus 5 looks",
        ],
        note="No renewal, no paying for features you never use. Plus the steps to build your own with Claude.",
        addon="Add Your AI Video Editor at checkout for $24",
        u=TC + "my-daily-board/",
        reel=(ig("DhA2StUxIbU"), "Watch my board in action"),
        img="claude-dailyboard",
        extra=("/my-daily-board/", "Already have it? Open your board"),
        kw="claude daily board classroom screen projector timer noise meter attendance question morning name picker group maker",
    ),
    dict(
        t="Your AI Video Editor",
        price="$27 one time",
        hook="No timeline. No CapCut at 10pm.",
        d="The exact setup I use to turn my phone videos into finished reels with titles, captions, and sound effects... just by telling Claude what I want.",
        bullets=[
            "Hook titles, captions, and screenshots",
            "Sound effects that pop at the right moment",
            "Works on Mac and Windows",
            "Your videos stay on your own computer",
        ],
        note="You'll need a paid Claude plan (Pro or Max) to run it.",
        addon="Add The Teacher Helper Project at checkout for $24",
        u=TC + "ai-video-editor/",
        img="claude-videoeditor",
        kw="claude ai video editor reels captions instagram tiktok content creator",
    ),
    dict(
        t="The Teacher Helper Project",
        price="$27 one time",
        hook="Set it up ONE time, then just say the name of a shortcut.",
        d="The playbook I drop into Claude so it plans, differentiates, and writes the way I do.",
        bullets=[
            "47 ready-to-run shortcuts",
            "Backwards Unit, Sub Plans, Three Levels",
            "Tricky Parent Email, Workshop Board, and more",
            "Your download link always has the newest version",
        ],
        note="Beginner to advanced, all in one PDF.",
        addon="Add My Daily Board at checkout for $24",
        u=TC + "claude-guide-the-teacher-helper-project/",
        img="claude-teacherhelper",
        reel=(ig("Desvw-WTv6l"), "Watch Claude build my workshop board"),
        kw="claude guide teacher helper project prompts moves shortcuts lesson planning differentiation sub plans parent email",
    ),
    dict(
        t="How I Use Claude to Run My Business",
        price="$27 one time",
        hook="24 shortcuts for making content, selling your stuff, pitching brands, and keeping it all straight.",
        d="For teachers, creators, and anyone with something to sell.",
        bullets=[
            "Make your content: Script It, Caption It, and more",
            "Make something to sell, from idea to sales page",
            "Get paid by brands: rate card, cold pitch, counter offer",
            "Run it all: money tracker and brand deal tracker",
        ],
        note="Works on Claude's free plan. You only need a paid plan for the autopilot shortcut.",
        addon="Add Your AI Video Editor at checkout for $24",
        u=TC + "using-claude-to-run-a-teacher-business/",
        img="claude-business",
        kw="ai claude business sell content brand deals creator pricing",
    ),
]

# Claude reels for the "See here" row, most viewed first (views as of Dec 21, 2026)
CLAUDE_REELS = [
    (ig("DZdWKfXh55X"), "Backwards planning with Claude", "10.5K views"),
    (ig("DazQIb2zTvd"), "Claude adds photos to my Canva", "8.2K views"),
    (ig("DV36MQkk3RD"), "Claude builds my content plan", "6.3K views"),
    (ig("DbvxI8TT2KU"), "My annotation packet skill", "6K views"),
    (ig("Dc6Y1Uvz0KY"), "History posters with Claude Design", "5.8K views"),
    (ig("DWANJH3AH3l"), "End of year planning with Claude", "5.1K views"),
]

TOOLKIT = {
    "eyebrow": "Run your whole year",
    "headline": "The " + TOOLKIT_NAME,
    "body": "Agenda slides, planning templates, annotation guides, icebreakers, classroom setup, and all my AI guides in ONE Google Drive that keeps growing. It's how I stay in charge of my plans instead of the other way around.",
    "img": "bts",
    "url": TC + "back-to-school-growing-drive/",
    "tour": "https://drive.google.com/file/d/1rEnuz_vUuhykzUCSE13qe1e6TwAFw3R3/view?usp=drive_link",
    "reel": ig("DZsWa_uDBBw"),
}

POPULAR_REELS = [
    (ig("DbBoju3veLA"), "A whole year of agenda slides"),
    (ig("DX-s1VWzEqv"), "How I annotate"),
    (ig("DbYdTMAE6j0"), "Hot Takes first day activity"),
]
