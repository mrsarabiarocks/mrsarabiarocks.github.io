"""Build /short-stories/ (the Short Story Must-Have List). All the words and links live in this file.

    python3 _source/v2/stories.py                     writes short-stories/index.html
    python3 _source/v2/stories.py preview OUTFOLDER   makes a private preview folder (images copied in)

When a new unit is ready, move its story from SOON to UNITS and give it a link.
"""
import html, pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PREVIEW = sys.argv[1:2] == ["preview"]
e = html.escape

src = (HERE / "theme_pages.py").read_text().split("for rel, (cls, subs) in PAGES.items():")[0]
ns = {"__file__": str(HERE / "theme_pages.py")}
exec(src, ns)

TC = "https://mrsarabiarocks.thrivecart.com/"
DRIVE = TC + "pbl-growing-drive/"
ANY = TC + "novel-choice-project-1-pager--character-feature/"
POE = TC + "edgar-allan-poe-4-week-bundle/"
LIST = TC + "ela-must-read-list-short-stories--novels/"
DRIVE_PRICE, ANY_PRICE, POE_PRICE = "$35", "$5", "$16"

# rank, title, author, (low grade, high grade), genre, hook, project, button words, link, cover
TOP = [
 (10, "There Will Come Soft Rains", "Ray Bradbury", (6, 10), "Sci-fi", "No people. Just a smart house still running its routine after everyone's gone.", "Standards-aligned annotation pages", "Get it in the PBL Drive", DRIVE, "softrains"),
 (9, "The Monsters Are Due on Maple Street", "Rod Serling", (6, 9), "Suspense", "One power outage and a whole neighborhood turns on each other. (Technically a teleplay, don't @ me.)", "Annotations + a real-life Maple Street simulation", "Get it in the PBL Drive", DRIVE, None),
 (8, "All Summer in a Day", "Ray Bradbury", (5, 9), "Sci-fi", "A class of kids, one girl, one hour of sun, and a closet.", "5-day unit + figurative language in music posters", "Get it in the PBL Drive", DRIVE, None),
 (7, "The Masque of the Red Death", "Edgar Allan Poe", (7, 12), "Horror", "A party during a plague, seven colored rooms, and a guest nobody invited.", "Annotations + a symbolism flipbook", "Get the Masque unit", TC + "masque-of-the-red-death/", "masque"),
 (6, "The Cask of Amontillado", "Edgar Allan Poe", (8, 12), "Horror", "\"For the love of God, Montresor!\" If you know, you know.", "An illustrated plot diagram and a gallery walk", f"Get it in the Poe bundle, {POE_PRICE}", POE, "cask"),
 (5, "Lamb to the Slaughter", "Roald Dahl", (7, 12), "Twist ending", "A frozen leg of lamb. That's all I'm saying.", None, None, None, None),
 (4, "The Monkey's Paw", "W. W. Jacobs", (7, 11), "Horror", "Three wishes, and every single one goes wrong. That knock at the door still gets me.", "A whole week of tracking the foreshadowing", "Get the Monkey's Paw unit", TC + "the-monkeys-paw-5-day-foreshadowing-unit/", "monkey"),
 (3, "The Tell-Tale Heart", "Edgar Allan Poe", (6, 10), "Horror", "Read it out loud with the lights off and watch 25 kids hold their breath.", "They turn it into a movie poster", "Get the Tell-Tale Heart unit", TC + "poe-tell-tale-heart/", "telltale"),
 (2, "The Landlady", "Roald Dahl", (6, 10), "Horror", "The tea. The guest book. The parrot. One of the best endings ever.", "They turn it into a breaking news report", "Get it in the PBL Drive", DRIVE, None),
 (1, "The Lottery", "Shirley Jackson", (7, 12), "Suspense", "The Roman Empire of disturbing short stories. Say nothing. Just let them read.", "We make memes about it (yes, really)", "Get the meme lesson FREE", TC + "the-lottery-meme--lesson-activity/", "lottery"),
]

# Michaela's ranked top 10 projects (sent 2026-12-28), in their own words
# rank, project, pairs with, pitch, button words, link, cover, small extra link (words, link)
OUTSIDERS = TC + "outsiders-novel-study/"
PROJECTS = [
 (10, "Poetry to Persuade", "Prisoner of My Country", "My students write poetry that actually argues something. It's persuasive writing, but make it poetry.", "Get it in the PBL Drive", DRIVE, None, None),
 (9, "The Slam Letter", "Hamilton vs. Jefferson and the Cabinet Battles", "Two characters who can't stand each other write each other a letter. In history, it's Hamilton versus Jefferson during Washington's biggest dilemmas. You know I had to.", "Get it in the PBL Drive", DRIVE, "tpt10763118", None),
 (8, "The Real Estate Brochure", "The Fall of the House of Usher", "Students track every feature of that house and what it symbolizes, then try to SELL it. Disclaimer page required.", "Get the Usher unit", TC + "poe-usher-mini-unit-fully-editable/", "usher", None),
 (7, "The Multiple Intelligences Unit", "a character who figures out who they are, like Ponyboy in The Outsiders", "My students learn how THEY learn best.", "Get it in the PBL Drive", DRIVE, None, ("Teaching The Outsiders? Get my novel study", OUTSIDERS)),
 (6, "The Some Good News Newscast", "any feel-good story where the focus is the good", "My students become news anchors, and honestly, we all need more good news.", "Get the newscast project", TC + "some-good-news-sgn-newscast-project/", "sgn", None),
 (5, "Figurative Language in Music", "any well-written story, but Bradbury is the king of figurative language", "Students find it in the story, then find it in the songs they actually listen to.", "Get it in the PBL Drive", DRIVE, "tpt9746836", None),
 (4, "The TIME Magazine Character Feature", "any short story, but I love it as a novel summative", "Who's the person of the year in your book, and WHY?", f"Get the choice project, {ANY_PRICE}", ANY, None, None),
 (3, "The Movie Premiere Poster", "The Tell-Tale Heart", "Tagline, cast, critic quotes, the whole thing. My absolute favorite to hang in the hallway.", "Get the Tell-Tale Heart unit", TC + "poe-tell-tale-heart/", "telltale", None),
 (2, "The Allegory Connection Flipbook", "The Masque of the Red Death", "One story can stand for an entire idea: seven rooms, seven stages of life, one uninvited guest. The writing that comes out of this one is SO deep, and the final product? Obsessed.", "Get the Masque unit", TC + "masque-of-the-red-death/", "masque", None),
 (1, "The One-Pager", "any novel or short story", "I know. \"Overdone.\" Not when it's a summative you build with your students over weeks and weeks. By the end, that one page holds everything they learned about the book. Nothing beats it.", f"Get the choice project, {ANY_PRICE}", ANY, "novel", None),
]

# title, author, grades, genre, hook, project, button words, link
UNITS = [
 ("The Fall of the House of Usher", "Edgar Allan Poe", (8, 12), "Horror", "A crumbling house, a very unwell family, and a guest who should have left.", "House for Sale brochure", "Get the Usher unit", TC + "poe-usher-mini-unit-fully-editable/"),
 ("The Raven", "Edgar Allan Poe", (7, 12), "Horror", "Okay, it's a poem. A grieving man, a midnight knock, and a bird with one word.", "Their own visual version of the poem", "Get the Raven unit", TC + "edgar-allan-poe-the-raven-mini-unit/"),
 ("After Twenty Years", "O. Henry", (6, 9), "Twist ending", "Two best friends promise to meet in twenty years. Same spot, same time.", "5-day unit with a Wanted poster", "Get it in the PBL Drive", DRIVE),
 ("The Ransom of Red Chief", "O. Henry", (6, 9), "Funny", "Two crooks kidnap the wrong kid. SO wrong.", "Annotation pages", "Get it in the PBL Drive", DRIVE),
 ("The Gift of the Magi", "O. Henry", (6, 10), "Twist ending", "A broke young couple, two perfect Christmas gifts, and one big problem.", "Gift Shop project", "Get it in the PBL Drive", DRIVE),
 ("The Little Match Girl", "Hans Christian Andersen", (5, 8), "Holiday", "A freezing girl, a handful of matches, and what she sees in the light.", "Be the Light project", "Get it in the PBL Drive", DRIVE),
 ("The Fir Tree", "Hans Christian Andersen", (5, 8), "Holiday", "A little tree can't wait to grow up. Then it does.", "Fir Tree Museum project", "Get it in the PBL Drive", DRIVE),
 ("Christmas Every Day", "William Dean Howells", (5, 7), "Holiday", "A girl wishes for Christmas every single day. She gets it.", "Wish Review Board project", "Get it in the PBL Drive", DRIVE),
 ("A Kidnapped Santa Claus", "L. Frank Baum", (5, 7), "Holiday", "Somebody takes Santa on Christmas Eve. From the author of The Wizard of Oz!", "Character card collection", "Get it in the PBL Drive", DRIVE),
]

# title, author, grades, genre, hook
SOON = [
 ("Thank You, M'am", "Langston Hughes", (6, 9), "Realistic", "A boy tries to steal a purse. The woman's response is not what he expects."),
 ("Charles", "Shirley Jackson", (5, 8), "Twist ending", "Laurie comes home from kindergarten every day with stories about the worst kid in class."),
 ("The Fun They Had", "Isaac Asimov", (5, 8), "Sci-fi", "Two kids in the future find a real paper book and wonder what school used to be like."),
 ("Examination Day", "Henry Slesar", (6, 10), "Sci-fi", "A boy gets ready for a government test. His parents are weirdly nervous about it."),
 ("The Sniper", "Liam O'Flaherty", (7, 12), "Twist ending", "Two snipers, two rooftops, one very long night in Dublin."),
 ("Salvation", "Langston Hughes", (8, 12), "Realistic", "A true story: a boy waits at a church revival for something to happen to him."),
 ("Just Lather, That's All", "Hernando Téllez", (8, 12), "Suspense", "A barber's enemy sits down in his chair and asks for a shave. (Also called Lather and Nothing Else.)"),
 ("The Bet", "Anton Chekhov", (8, 12), "Twist ending", "Fifteen years alone in a room for two million. Would you do it?"),
 ("The Most Dangerous Game", "Richard Connell", (7, 12), "Suspense", "A famous hunter washes up on an island where the host is bored of hunting animals."),
 ("Harrison Bergeron", "Kurt Vonnegut", (7, 12), "Sci-fi", "Everyone is finally equal. The government makes sure of it."),
 ("The Interlopers", "Saki", (7, 12), "Twist ending", "Two enemies, one dark forest, and one very bad storm."),
 ("The Lady, or the Tiger?", "Frank R. Stockton", (6, 10), "Twist ending", "Two doors. Your class WILL argue about this one."),
 ("The Veldt", "Ray Bradbury", (7, 11), "Sci-fi", "The kids' virtual reality nursery is stuck on Africa, and the lions look hungry."),
 ("A Sound of Thunder", "Ray Bradbury", (6, 10), "Sci-fi", "A dinosaur hunt through time with one rule: stay on the path."),
 ("Zero Hour", "Ray Bradbury", (6, 10), "Sci-fi", "All the little kids are playing the same new game. It's called Invasion."),
 ("Flowers for Algernon", "Daniel Keyes", (7, 12), "Sci-fi", "Charlie has an operation to make him smarter, and he writes down all of it."),
 ("The Necklace", "Guy de Maupassant", (7, 11), "Twist ending", "One borrowed necklace, one perfect party, ten very hard years."),
 ("The Scarlet Ibis", "James Hurst", (8, 12), "Realistic", "A boy pushes his little brother to keep up. Bring tissues."),
 ("The Highwayman", "Alfred Noyes", (6, 10), "Historical", "A story poem with an outlaw, an innkeeper's daughter, and moonlight."),
 ("The White Circle", "John Bell Clayton", (7, 10), "Realistic", "A boy, a bully, an apple tree, and a chance at revenge."),
 ("The Last Leaf", "O. Henry", (7, 11), "Twist ending", "A sick artist decides she'll go when the last leaf on the vine falls."),
 ("The Chaser", "John Collier", (8, 12), "Funny", "A lovesick guy shops for a potion. The seller is a little too helpful."),
 ("Click-Clack the Rattlebag", "Neil Gaiman", (6, 10), "Horror", "A little boy wants a bedtime story, and the upstairs hallway is very dark."),
 ("Three Skeleton Key", "George G. Toudouze", (6, 10), "Horror", "Three men in a lighthouse and a ship full of rats."),
 ("Button, Button", "Richard Matheson", (7, 11), "Suspense", "Push the button and you get the money. Someone you don't know dies."),
 ("Zoo", "Edward D. Hoch", (5, 9), "Sci-fi", "An alien zoo comes to town. So who is looking at who?"),
 ("The Elevator", "William Sleator", (5, 9), "Horror", "A nervous boy, an old elevator, and a lady who keeps staring."),
 ("The Man in the Well", "Ira Sher", (8, 12), "Suspense", "Kids find a man stuck in a well. They don't tell anyone."),
 ("The Black Cat", "Edgar Allan Poe", (9, 12), "Horror", "A man who loves animals, until he doesn't. Poe at his darkest."),
 ("August Heat", "W. F. Harvey", (7, 11), "Horror", "An artist sketches a stranger. Then he meets him."),
 ("Leiningen Versus the Ants", "Carl Stephenson", (7, 11), "Suspense", "One stubborn plantation owner. Miles and miles of ants."),
 ("To Build a Fire", "Jack London", (7, 12), "Suspense", "A man, a dog, and a cold he does not take seriously enough."),
 ("To Serve Man", "Damon Knight", (7, 12), "Sci-fi", "The aliens are so nice! They even left a book. (Yes, the Twilight Zone one.)"),
 ("Bargain", "A. B. Guthrie Jr.", (7, 10), "Twist ending", "A quiet shopkeeper, a town bully, and a freezing trip for supplies."),
 ("4 O'Clock", "Price Day", (7, 11), "Twist ending", "A man decides he can punish every evil person on Earth at exactly four o'clock."),
 ("The Portable Phonograph", "Walter Van Tilburg Clark", (8, 12), "Sci-fi", "After the war, a few survivors, a few records, and a lot of silence."),
 ("Calling Mexico", "Ray Bradbury", (8, 12), "Realistic", "An old man picks up the phone to hear a city he loves one more time. From Dandelion Wine."),
 ("Eleven", "Sandra Cisneros", (5, 8), "Realistic", "It's Rachel's birthday, and the teacher says that ugly red sweater is hers."),
 ("Seventh Grade", "Gary Soto", (5, 8), "Funny", "Victor tells his French teacher he speaks French. He does not speak French."),
 ("The Medicine Bag", "Virginia Driving Hawk Sneve", (6, 8), "Realistic", "Martin's Lakota great-grandfather shows up, and Martin is embarrassed. At first."),
 ("The Treasure of Lemon Brown", "Walter Dean Myers", (6, 8), "Realistic", "Greg ducks into an empty building in Harlem and finds out he isn't alone."),
 ("Raymond's Run", "Toni Cade Bambara", (6, 8), "Realistic", "Squeaky is the fastest kid in Harlem, and she'll tell you all about it."),
 ("The Stolen Party", "Liliana Heker", (6, 9), "Twist ending", "Rosaura is SURE she was invited to the party as a friend."),
 ("The Paper Menagerie", "Ken Liu", (8, 12), "Magical", "A mom's origami animals come to life. Then her son grows up. Tissues again."),
 ("The Story of an Hour", "Kate Chopin", (9, 12), "Twist ending", "A wife gets terrible news, and then feels something she isn't supposed to."),
 ("An Occurrence at Owl Creek Bridge", "Ambrose Bierce", (9, 12), "Twist ending", "A man on a bridge, a rope, and a wild escape."),
 ("Telephone Conversation", "Wole Soyinka", (9, 12), "Satire", "A poem about one phone call, one apartment, and one awful question."),
 ("The Yellow Wallpaper", "Charlotte Perkins Gilman", (10, 12), "Horror", "She's supposed to be resting. She's watching the wallpaper instead."),
 ("A Rose for Emily", "William Faulkner", (10, 12), "Horror", "The whole town wonders what is inside Miss Emily's house."),
 ("The October Game", "Ray Bradbury", (10, 12), "Horror", "A Halloween party game in a dark cellar. Read it yourself first!"),
 ("Désirée's Baby", "Kate Chopin", (9, 12), "Twist ending", "A baby, a marriage, and a secret in old Louisiana."),
 ("A Modest Proposal", "Jonathan Swift", (10, 12), "Satire", "An essay, not a story, with the most outrageous solution ever."),
 ("The Egg", "Sherwood Anderson", (9, 12), "Realistic", "A dad, a failed chicken farm, and one doomed egg trick."),
 ("A Good Man Is Hard to Find", "Flannery O'Connor", (10, 12), "Suspense", "A family road trip takes one wrong turn. Read it yourself first!"),
 ("The Ones Who Walk Away from Omelas", "Ursula K. Le Guin", (9, 12), "Sci-fi", "A perfect, happy city with one terrible secret."),
 ("The Fliers of Gy", "Ursula K. Le Guin", (9, 12), "Sci-fi", "In this world a few people grow wings. It isn't good news."),
 ("Nightfall", "Isaac Asimov", (9, 12), "Sci-fi", "A planet with six suns is about to see the dark for the first time."),
 ("The Jaunt", "Stephen King", (10, 12), "Horror", "A family gets ready to teleport to Mars. There's one rule. Read it yourself first!"),
 ("Man from the South", "Roald Dahl", (8, 12), "Suspense", "A bet by the pool: a brand new car against one little finger."),
 ("The Birthmark", "Nathaniel Hawthorne", (9, 12), "Horror", "A scientist can't stop staring at the one tiny flaw on his wife's face."),
 ("The Pardoner's Tale", "Geoffrey Chaucer", (10, 12), "Twist ending", "Three friends go looking for Death and find a pile of gold."),
 ("Mother Savage", "Guy de Maupassant", (9, 12), "Suspense", "A mother, four enemy soldiers in her house, and a letter about her son."),
 ("Recitatif", "Toni Morrison", (10, 12), "Realistic", "Two girls, one Black and one white. Morrison never tells you which."),
 ("Death by Landscape", "Margaret Atwood", (10, 12), "Suspense", "Two girls go on a camp canoe trip. One comes back."),
 ("Ponies", "Kij Johnson", (11, 12), "Horror", "What would you give up to be popular? VERY dark. Read it yourself first!"),
 ("I Have No Mouth, and I Must Scream", "Harlan Ellison", (12, 12), "Sci-fi", "The last five people on Earth and the computer that hates them. Seniors only, very mature."),
]

# What each story teaches best. The first one is the main one. The filter menu is built from these.
TEACH = {
 "There Will Come Soft Rains": "Personification, Setting, Irony, Theme",
 "The Monsters Are Due on Maple Street": "Theme, Conflict, Irony, Mood",
 "All Summer in a Day": "Figurative language, Setting, Conflict, Theme",
 "The Masque of the Red Death": "Allegory, Symbolism, Irony, Mood",
 "The Cask of Amontillado": "Irony, Unreliable narrator, Foreshadowing, Symbolism",
 "Lamb to the Slaughter": "Irony, Characterization, Symbolism",
 "The Monkey's Paw": "Foreshadowing, Symbolism, Theme, Mood",
 "The Tell-Tale Heart": "Point of view, Unreliable narrator, Flashback, Symbolism",
 "The Landlady": "Foreshadowing, Irony, Characterization",
 "The Lottery": "Irony, Foreshadowing, Symbolism, Theme",
 "The Fall of the House of Usher": "Mood, Symbolism, Setting, Figurative language",
 "The Raven": "Symbolism, Mood, Figurative language",
 "After Twenty Years": "Irony, Plot structure, Foreshadowing",
 "The Ransom of Red Chief": "Irony, Point of view, Characterization",
 "The Gift of the Magi": "Irony, Theme, Allusion",
 "The Little Match Girl": "Symbolism, Imagery, Theme",
 "The Fir Tree": "Personification, Theme, Symbolism",
 "Christmas Every Day": "Theme, Irony",
 "A Kidnapped Santa Claus": "Characterization, Conflict, Allegory",
 "Thank You, M'am": "Characterization, Theme, Conflict",
 "Charles": "Foreshadowing, Irony, Point of view",
 "The Fun They Had": "Irony, Setting, Theme",
 "Examination Day": "Foreshadowing, Irony, Theme",
 "The Sniper": "Irony, Conflict, Mood",
 "Salvation": "Irony, Conflict, Point of view",
 "Just Lather, That's All": "Conflict, Point of view, Irony",
 "The Bet": "Theme, Irony, Flashback",
 "The Most Dangerous Game": "Conflict, Foreshadowing, Irony, Setting",
 "Harrison Bergeron": "Satire, Irony, Theme",
 "The Interlopers": "Irony, Conflict, Setting",
 "The Lady, or the Tiger?": "Plot structure, Conflict, Characterization",
 "The Veldt": "Foreshadowing, Theme, Allusion",
 "A Sound of Thunder": "Foreshadowing, Figurative language, Theme",
 "Zero Hour": "Foreshadowing, Irony, Theme",
 "Flowers for Algernon": "Point of view, Characterization, Irony",
 "The Necklace": "Irony, Symbolism, Characterization",
 "The Scarlet Ibis": "Symbolism, Foreshadowing, Flashback, Theme",
 "The Highwayman": "Figurative language, Imagery, Mood",
 "The White Circle": "Conflict, Symbolism, Characterization",
 "The Last Leaf": "Symbolism, Irony, Personification",
 "The Chaser": "Irony, Satire, Foreshadowing",
 "Click-Clack the Rattlebag": "Foreshadowing, Mood, Point of view",
 "Three Skeleton Key": "Mood, Setting, Conflict",
 "Button, Button": "Conflict, Irony, Theme",
 "Zoo": "Point of view, Irony, Theme",
 "The Elevator": "Mood, Foreshadowing, Characterization",
 "The Man in the Well": "Theme, Conflict, Point of view",
 "The Black Cat": "Unreliable narrator, Symbolism, Foreshadowing, Flashback",
 "August Heat": "Foreshadowing, Mood, Plot structure",
 "Leiningen Versus the Ants": "Conflict, Characterization, Figurative language",
 "To Build a Fire": "Setting, Conflict, Foreshadowing, Irony",
 "To Serve Man": "Irony, Foreshadowing",
 "Bargain": "Foreshadowing, Characterization, Point of view",
 "4 O'Clock": "Irony, Characterization",
 "The Portable Phonograph": "Setting, Mood, Imagery, Symbolism",
 "Calling Mexico": "Imagery, Figurative language, Theme",
 "Eleven": "Figurative language, Point of view, Characterization",
 "Seventh Grade": "Characterization, Conflict, Irony",
 "The Medicine Bag": "Symbolism, Conflict, Theme",
 "The Treasure of Lemon Brown": "Symbolism, Theme, Setting",
 "Raymond's Run": "Point of view, Characterization, Theme",
 "The Stolen Party": "Irony, Foreshadowing, Conflict",
 "The Paper Menagerie": "Symbolism, Flashback, Conflict",
 "The Story of an Hour": "Irony, Symbolism, Foreshadowing",
 "An Occurrence at Owl Creek Bridge": "Plot structure, Flashback, Point of view",
 "Telephone Conversation": "Satire, Irony, Imagery",
 "The Yellow Wallpaper": "Unreliable narrator, Symbolism, Point of view",
 "A Rose for Emily": "Plot structure, Foreshadowing, Symbolism, Point of view",
 "The October Game": "Foreshadowing, Mood, Irony",
 "Désirée's Baby": "Irony, Foreshadowing, Symbolism",
 "A Modest Proposal": "Satire, Irony, Point of view",
 "The Egg": "Symbolism, Point of view, Irony",
 "A Good Man Is Hard to Find": "Foreshadowing, Irony, Characterization",
 "The Ones Who Walk Away from Omelas": "Allegory, Theme, Symbolism",
 "The Fliers of Gy": "Symbolism, Allegory, Theme",
 "Nightfall": "Setting, Conflict, Theme",
 "The Jaunt": "Foreshadowing, Plot structure, Irony",
 "Man from the South": "Foreshadowing, Characterization, Mood",
 "The Birthmark": "Symbolism, Allegory, Foreshadowing",
 "The Pardoner's Tale": "Irony, Allegory, Personification",
 "Mother Savage": "Irony, Plot structure, Conflict",
 "Recitatif": "Characterization, Point of view, Symbolism",
 "Death by Landscape": "Setting, Symbolism, Flashback",
 "Ponies": "Allegory, Symbolism, Satire",
 "I Have No Mouth, and I Must Scream": "Point of view, Conflict, Theme",
}
TEACH = {t: v.split(", ") for t, v in TEACH.items()}

# one line on why it works, for the top 10 cards
WHY = {
 "There Will Come Soft Rains": "The house acts more human than anyone left.",
 "The Monsters Are Due on Maple Street": "Who are the real monsters? Go!",
 "All Summer in a Day": "Bradbury builds a whole planet out of similes and metaphors.",
 "The Masque of the Red Death": "Every room means something, and a prince named Prospero is about to run out of luck.",
 "The Cask of Amontillado": "A man named Fortunato has the worst luck ever.",
 "Lamb to the Slaughter": "The kids know something the police don't.",
 "The Monkey's Paw": "The clues are there from page one.",
 "The Tell-Tale Heart": "He swears he's sane, and he's the only one telling the story.",
 "The Landlady": "Go back and count the clues they missed.",
 "The Lottery": "Sunny day, happy town, and then the ending.",
}

# a color for each kind of story
KIND = {"Horror": "#D6C6FF", "Suspense": "#BBD4FF", "Twist ending": "#FFE072", "Sci-fi": "#A5E8DA", "Realistic": "#FFC79F",
        "Funny": "#D3EE8C", "Holiday": "#FFB4AE", "Historical": "#E5D0AE", "Satire": "#C8D3DD", "Magical": "#F3C6EF"}

def grades(g): return f"Grade {g[0]}" if g[0] == g[1] else f"Grades {g[0]} to {g[1]}"
def link(u, words, cls="btn"): return f'<a class="{cls}" href="{e(u)}" target="_blank" rel="noopener">{e(words)}</a>'
SOONLINE = f'<p class="soon">My unit is <a href="{DRIVE}" target="_blank" rel="noopener">coming soon to the PBL Drive</a></p>'
TINT = ["#FDE0F0", "#DCE6FF", "#FFF1C9", "#E9E1FF"]
def tags(t): return '<ul class="els" aria-label="Teaches">' + "".join(f"<li>{x}</li>" for x in TEACH[t]) + "</ul>"

def top(i, s):
    n, t, a, g, genre, hook, proj, words, u, img = s
    pic = f'<img src="/covers/{img}.webp" alt="" loading="lazy">' if img else f'<b class="blk">{e(t)}</b>'
    act = (f'<p class="proj"><strong>The project:</strong> {e(proj)}</p>{link(u, words)}' if proj else
           f'<p class="proj"><strong>The project:</strong> use my any-story choice project for now</p>{link(ANY, f"Get the any-story project, {ANY_PRICE}")}{SOONLINE}')
    if t == "There Will Come Soft Rains":
        act += '<p class="soon"><a href="https://drive.google.com/file/d/1CuyV5YSYOY7Dfu5ytJEcJgpHS5V0jo0T/view" target="_blank" rel="noopener">Or grab just the annotations, free</a></p>'
    return (f'<li class="top"><div class="pic" style="background:{TINT[i % 4]}">{pic}<span class="num blk">{n}</span></div>'
            f'<div class="tx"><h3>{e(t)}</h3><p class="by">{e(a)} · {grades(g)} · {genre}</p><p>{e(hook)}</p>'
            f'<p class="proj"><strong>Teach it for {TEACH[t][0].lower()}:</strong> {e(WHY[t])}</p>{act}</div></li>')

def project(i, s):
    n, t, pair, pitch, words, u, img, extra = s
    pic = f'<img src="/covers/{img}.webp" alt="" loading="lazy">' if img else f'<b class="blk">{e(t)}</b>'
    more = f'<p class="soon">{link(extra[1], extra[0], "")}</p>' if extra else ""
    return (f'<li class="top"><div class="pic" style="background:{TINT[(i + 1) % 4]}">{pic}<span class="num blk">{n}</span></div>'
            f'<div class="tx"><h3>{e(t)}</h3><p class="proj"><strong>Pair it with:</strong> {e(pair)}</p><p>{e(pitch)}</p>{link(u, words)}{more}</div></li>')

def card(t, a, g, genre, hook, proj, words, u):
    bands = [b for b, (lo, hi) in {"56": (5, 6), "78": (7, 8), "912": (9, 12)}.items() if g[0] <= hi and g[1] >= lo]
    k = f"{t} {a} {genre} {' '.join(TEACH[t])}".lower().replace("é", "e").replace("'", "")
    foot = (f'<p class="proj"><strong>My project:</strong> {e(proj)}</p>{link(u, words, "btn hot")}' if proj else
            f'<p class="later"><b>Unit coming soon</b>{link(ANY, "Use my any-story project", "")}</p>')
    return (f'<li class="it{" mine" if proj else ""}" data-k="{e(k)}" data-g="{" ".join(bands)}" data-m="{e(genre)}" data-l="{"|".join(TEACH[t])}" data-p="{int(bool(proj))}">'
            f'<p class="kind" style="background:{KIND[genre]}"><b>{genre}</b><span>{grades(g)}</span></p>'
            f'<div class="tx"><h3>{e(t)}</h3><p class="by">{e(a)}</p><p>{e(hook)}</p>{tags(t)}<div class="foot">{foot}</div></div></li>')

# everything goes in one list, Michaela's units first, then youngest to oldest
rows = [s[1:9] for s in reversed(TOP) if s[6]] + UNITS
rest = [s[1:9] for s in TOP if not s[6]] + [s + (None, None, None) for s in SOON]
rest.sort(key=lambda s: s[2])
ALL = rows + rest
names = [s[0] for s in ALL]
total, ready = len(ALL), len(rows)
assert len(set(names)) == total, "a story is listed twice"
assert set(names) == set(TEACH), set(names) ^ set(TEACH)
genres = sorted({s[3] for s in ALL})
assert set(genres) <= set(KIND)
elements = sorted({x for v in TEACH.values() for x in v})
opts = lambda xs: "".join(f"<option>{x}</option>" for x in xs)
DESC = f"{total} short stories for grades 5 to 12, the literary elements each one teaches, and the project I pair with it."

css = """
.t26-stories{--pop:#F04BA7;--deep:#A3125F}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:#fff;color:#111;font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3,p,ul,ol{margin:0;padding:0}ul,ol{list-style:none}a{color:#111}img{display:block;max-width:100%}
[hidden]{display:none!important}:focus-visible{outline:3px solid var(--deep);outline-offset:3px}
.wrap{max-width:1200px;margin:0 auto;padding:0 24px}
.blk{font-family:"Titan One",Impact,sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.03em;line-height:1.08}
.scr{font-family:Pacifico,cursive;font-weight:400;line-height:1.25}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:8px 18px;background:#111;color:#fff;border:2px solid #111;font-weight:800;font-size:14px;line-height:1.25;text-align:center;text-decoration:none;transition:transform .18s cubic-bezier(.34,1.56,.64,1)}
.btn:hover{background:#fff;color:#111;transform:translate(-2px,-3px)}.ghost{background:#fff;color:#111}.ghost:hover{background:#111;color:#fff}
.big{min-height:56px;font-size:17px;padding:10px 26px}
.hero{background:#FDE0F0;border-bottom:2px solid #111;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:40px;align-items:center;padding-top:52px;padding-bottom:52px}
.hero h1{font-size:clamp(38px,5.4vw,72px);color:var(--pop);-webkit-text-stroke:2px #111;paint-order:stroke fill;text-shadow:4px 4px 0 #111}
.hero h1 .scr{display:block;color:#111;-webkit-text-stroke:0;text-shadow:none;text-transform:none;letter-spacing:0;font-size:.72em}
.hero p{font-size:18px;max-width:34em;margin:18px 0 22px}.go{display:flex;flex-wrap:wrap;gap:12px}
.pile{position:relative;height:400px}.pile img{position:absolute;width:44%;border:2px solid #111;box-shadow:6px 6px 0 #111}
.pile img:nth-child(1){left:0;top:26px;transform:rotate(-7deg)}.pile img:nth-child(2){right:0;top:4px;transform:rotate(6deg)}.pile img:nth-child(3){left:27%;top:74px;transform:rotate(-1deg);width:47%}
.bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.bar input,.bar select{min-height:48px;border:2px solid #111;background:#fff;color:#111;font:600 16px Inter,system-ui,sans-serif;padding:0 12px;border-radius:0;max-width:100%}
.bar input{flex:1 1 230px;min-width:0}.bar button{min-height:48px;padding:0 16px;border:2px solid #111;background:#fff;color:#111;font:800 14px Inter,system-ui,sans-serif;cursor:pointer}
.bar button[aria-pressed=true]{background:#111;color:#fff}.bar .goes,.hot{background:var(--pop);color:#111}.bar .goes{font-size:17px;padding:0 28px;box-shadow:3px 3px 0 #111}.bar .goes:hover,.hot:hover{background:#111;color:#fff}
.find{border-bottom:2px solid #111;padding:20px 0;background:#fff}.find h2{font-size:22px;margin-bottom:12px}
.line{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 20px;margin:20px 0 16px;font-size:16px}.line b{font-size:18px}.line button,.more button{font:800 15px Inter,system-ui,sans-serif;color:var(--deep);background:none;border:0;text-decoration:underline;cursor:pointer;min-height:44px;padding:0}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.it{border:2px solid #111;background:#fff;display:flex;flex-direction:column}.mine{box-shadow:5px 5px 0 var(--pop)}
.kind{display:flex;justify-content:space-between;gap:10px;border-bottom:2px solid #111;padding:8px 16px;font-size:14px}
.it .tx{padding:14px 16px 16px;align-items:stretch;gap:7px}.els{display:flex;flex-wrap:wrap;gap:6px;margin-top:3px}.els li{font-size:13px;font-weight:600;border:1.5px solid #111;border-radius:99px;padding:2px 10px}.els li.hit{background:#111;color:#fff}
.foot{margin-top:auto;padding-top:10px;display:flex;flex-direction:column;gap:8px}.later{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 12px;font-size:14px;border-top:1.5px solid #ccc;padding-top:9px}.later b{color:#444;font-weight:600}.later a{font-weight:800;color:var(--deep)}
.pickwrap{border:2px solid #111;background:#FDE0F0;padding:18px;margin-bottom:22px}.pickwrap:not([hidden]){display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:24px;align-items:center}.pickwrap>h3{font:400 clamp(20px,2.4vw,28px)/1.15 "Titan One",Impact,sans-serif;text-transform:uppercase}.pickwrap .cards{grid-template-columns:minmax(0,1fr)}
.more{text-align:center;margin-top:28px}.more .btn{color:#fff;background:#111;text-decoration:none;border:2px solid #111;min-height:56px;padding:10px 28px;font-size:17px}.more .btn:hover{background:#fff;color:#111}
section.s{padding:48px 0}.s h2{font-size:clamp(26px,3.4vw,38px)}.s .sub{font-size:17px;margin:8px 0 24px;max-width:42em}
.tops{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.top{border:2px solid #111;box-shadow:5px 5px 0 #111;display:flex;background:#fff}
.pic{position:relative;flex:0 0 38%;display:flex;align-items:center;justify-content:center;padding:18px 14px;border-right:2px solid #111}
.pic img{border:1.5px solid #111;width:100%;height:auto;max-width:170px}.pic b{font-size:clamp(17px,1.8vw,23px);text-align:center;padding-top:26px}
.num{position:absolute;left:-2px;top:-2px;background:var(--pop);border:2px solid #111;font-size:26px;min-width:50px;text-align:center;padding:6px 8px;color:#111}
.tx{padding:18px;display:flex;flex-direction:column;gap:8px;align-items:flex-start;flex:1;min-width:0}
h3{font-size:19px;line-height:1.2;font-weight:800}.by{font-size:14px;color:#444}.proj{font-size:15px}.top .btn{margin-top:auto}.soon{font-size:14px;color:#333}.soon a{font-weight:800;color:var(--deep)}
.pink{background:#FDE0F0;border-block:2px solid #111}.blue{background:#DCE6FF;border-block:2px solid #111}
.deal{display:grid;grid-template-columns:200px minmax(0,1fr);gap:34px;align-items:center}.deal img{border:2px solid #111;box-shadow:6px 6px 0 #111}
.deal p{font-size:18px;margin:12px 0 20px;max-width:40em}.none{font-size:18px;font-weight:700;padding:8px 0 24px}
footer{padding:26px 0;border-top:2px solid #111;font-size:14px}footer .wrap{display:flex;flex-wrap:wrap;gap:8px 22px}
@media(max-width:860px){.hero .wrap{grid-template-columns:minmax(0,1fr);padding-top:32px;padding-bottom:32px;gap:26px}.pile{height:300px;max-width:400px;width:100%}.tops{grid-template-columns:minmax(0,1fr)}.cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.wrap{padding:0 16px}.cards{grid-template-columns:minmax(0,1fr)}.deal{grid-template-columns:minmax(0,1fr)}.deal img{width:150px}.tx{padding:14px}.pic{flex-basis:34%;padding:14px 10px}.bar input{flex:1 1 100%}.bar select{flex:1 1 100%}.pickwrap:not([hidden]){grid-template-columns:minmax(0,1fr);gap:12px}.bar button{flex:1 1 auto;padding:0 10px}.bar .goes{flex:1 1 100%}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.btn{transition:none}}
"""

js = """{
const $=i=>document.getElementById(i),all=s=>[...document.querySelectorAll(s)],its=all('#list .it'),first=%d;
const st={q:'',g:'',m:'',l:'',p:false};let open=false;
const norm=t=>t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f'\u2019]/g,'').split(/\\s+/).filter(Boolean);
function run(){
const w=norm(st.q),on=!!(w.length||st.g||st.m||st.l||st.p),hits=its.filter(x=>{const d=x.dataset;return w.every(v=>d.k.includes(v))&&(!st.g||d.g.split(' ').includes(st.g))&&(!st.m||d.m===st.m)&&(!st.l||d.l.split('|').includes(st.l))&&(!st.p||d.p==='1')});
const show=on||open?hits:hits.slice(0,first);its.forEach(x=>{x.hidden=!show.includes(x);x.querySelectorAll('.els li').forEach(t=>t.classList.toggle('hit',t.textContent===st.l))});
$('count').textContent=on?hits.length+(hits.length===1?' story matches':' stories match'):its.length+' stories, my units first';
$('none').hidden=hits.length>0;$('clear').hidden=!on;$('more').hidden=on||open;
const box=$('pick');box.hidden=!on||hits.some(x=>x.dataset.p==='1');
if(!box.hidden){const ls=new Set(hits.flatMap(x=>x.dataset.l.split('|')).concat(st.l||[])),ms=new Set(hits.map(x=>x.dataset.m).concat(st.m||[])),score=x=>(st.g&&x.dataset.g.split(' ').includes(st.g)?6:0)+(x.dataset.l.split('|').includes(st.l)?8:0)+(ms.has(x.dataset.m)?3:0)+x.dataset.l.split('|').filter(v=>ls.has(v)).length;
const best=its.filter(x=>x.dataset.p==='1').reduce((a,b)=>score(b)>score(a)?b:a),c=best.cloneNode(true);c.hidden=false;$('pickcard').replaceChildren(c)}
$('q').value=$('q')===document.activeElement?$('q').value:st.q;$('m').value=st.m;$('l').value=st.l;$('p').setAttribute('aria-pressed',st.p);all('[data-band]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.band===st.g))}
$('topbar').addEventListener('submit',v=>{v.preventDefault();Object.assign(st,{q:$('q0').value,g:$('g0').value,m:$('m0').value,l:$('l0').value,p:false});run();$('find').scrollIntoView();$('findh').focus({preventScroll:true})});
$('bar').addEventListener('submit',v=>{v.preventDefault();$('q').blur()});
$('q').addEventListener('input',()=>{st.q=$('q').value;run()});['m','l'].forEach(i=>$(i).addEventListener('change',()=>{st[i]=$(i).value;run()}));
all('[data-band]').forEach(b=>b.addEventListener('click',()=>{st.g=st.g===b.dataset.band?'':b.dataset.band;run()}));$('p').addEventListener('click',()=>{st.p=!st.p;run()});
$('clear').addEventListener('click',()=>{Object.assign(st,{q:'',g:'',m:'',l:'',p:false});$('topbar').reset();$('q').value='';run()});
$('showall').addEventListener('click',()=>{open=true;run();its[first].querySelector('a').focus({preventScroll:true})});run()}""" % ready

URL = "https://mrsarabiarocks.com/short-stories/"
head = ns["header"]([("My top 10 stories", "#top-ten"), ("My top 10 projects", "#top-projects"), ("Find a story", "#find"), ("One project for any story", "#any")])
page = f"""<!DOCTYPE html>
<html lang="en" class="t26-stories">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Short Story Must-Have List</title>
<meta name="description" content="{e(DESC)}">
<meta property="og:type" content="website">
<meta property="og:title" content="The Short Story Must-Have List, Grades 5 to 12">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:image" content="https://mrsarabiarocks.com/covers/lottery.webp">
<meta property="og:url" content="{URL}">
<link rel="canonical" href="{URL}">
<link rel="icon" href="/favicon.png">
{ns["FONTS"]}
<link rel="stylesheet" href="/theme-2026.css?v={ns["VER"]}">
<style>{css}</style>
</head>
<body>
{head}
<main>
<div class="hero"><div class="wrap"><div>
<h1 class="blk"><span class="scr">the must-have list</span>Short stories they'll never forget</h1>
<p>{total} short stories for grades 5 to 12. See what each one teaches best, and grab the project if I have one.</p>
<div class="go"><a class="btn big" href="#top-ten">My top 10 stories</a><a class="btn big" href="#top-projects">My top 10 projects</a>{link(DRIVE, f"Get every project, {DRIVE_PRICE}", "btn ghost big")}</div>
</div><div class="pile" aria-hidden="true"><img src="/covers/telltale.webp" alt=""><img src="/covers/monkey.webp" alt=""><img src="/covers/lottery.webp" alt=""></div></div></div>

<div class="find"><div class="wrap"><h2 class="blk">Find your story</h2><form class="bar" id="topbar" role="search">
<input id="q0" type="search" placeholder="Search a story or author" aria-label="Search a story or author" autocomplete="off">
<select id="g0" aria-label="Grade"><option value="">Any grade</option><option value="56">Grades 5-6</option><option value="78">Grades 7-8</option><option value="912">Grades 9-12</option></select>
<select id="m0" aria-label="Kind of story"><option value="">Any kind of story</option>{opts(genres)}</select>
<select id="l0" aria-label="Literary element"><option value="">Any literary element</option>{opts(elements)}</select>
<button class="goes">Search</button></form></div></div>

<section class="s" id="top-ten"><div class="wrap"><h2 class="blk">The most disturbing, ranked</h2><p class="sub">My top 10 from the video, and the project I pair with each one.</p>
<ol class="tops">{"".join(top(i, s) for i, s in enumerate(TOP))}</ol></div></section>

<section class="s blue" id="top-projects"><div class="wrap"><h2 class="blk">My favorite projects, ranked</h2><p class="sub">My top 10 projects, and the stories I pair them with.</p>
<ol class="tops">{"".join(project(i, s) for i, s in enumerate(PROJECTS))}</ol></div></section>

<section class="s pink" id="drive"><div class="wrap deal"><img src="/covers/pbl.webp" alt="The PBL Google Drive"><div><h2 class="blk">Want more than 5 or 6 of these?</h2>
<p>Just get the Drive! My projects are $5 to $6 each on TPT. The PBL Google Drive is {DRIVE_PRICE} for 50+ projects, and every new story unit I make goes in there too. One payment, access for life.</p>
{link(DRIVE, f"Get the PBL Drive, {DRIVE_PRICE}", "btn big")}</div></div></section>

<section class="s" id="find"><div class="wrap"><h2 class="blk" id="findh" tabindex="-1" style="outline:0">Find a story</h2><p class="sub">Pink buttons are ready to teach right now. For everything else, my any-story project works with ALL of them, and I'm adding new units to the PBL Drive.</p>
<form class="bar" id="bar"><input id="q" type="search" placeholder="Search a story or author" aria-label="Search a story or author" autocomplete="off">
<button type="button" data-band="56" aria-pressed="false">Grades 5-6</button><button type="button" data-band="78" aria-pressed="false">Grades 7-8</button><button type="button" data-band="912" aria-pressed="false">Grades 9-12</button>
<select id="m" aria-label="Kind of story"><option value="">Any kind of story</option>{opts(genres)}</select><select id="l" aria-label="Literary element"><option value="">Any literary element</option>{opts(elements)}</select>
<button type="button" id="p" aria-pressed="false">Has a project</button></form>
<div class="line"><b id="count" role="status">{total} stories</b><button type="button" id="clear" hidden>Clear my search</button></div>
<p class="none" id="none" hidden>Hmm, I don't have that one yet! Try another word, or take one of mine.</p>
<div class="pickwrap" id="pick" hidden><h3>Want one that's ready to teach? Try this one of mine!</h3><ul class="cards" id="pickcard"></ul></div>
<ul class="cards" id="list">{"".join(card(*s) for s in ALL)}</ul>
<p class="more" id="more"><button type="button" class="btn" id="showall">Show me all {total} stories</button></p></div></section>

<section class="s blue" id="any"><div class="wrap deal"><img src="/covers/novel.webp" alt="Novel and short story choice project"><div><h2 class="blk">One project for ANY story</h2>
<p>Kids pick a one-pager or a magazine-style Person of the Year feature on a character. Sentence starters, rubrics, samples, and editable templates are all in there.</p>
<div class="go">{link(ANY, f"Get the any-story project, {ANY_PRICE}", "btn big")}{link(LIST, "Want novels too? Free must-read list", "btn ghost big")}</div></div></div></section>
</main>
<footer><div class="wrap"><strong>Michaela Arabia, The Balanced Teach</strong><a href="/">MrsArabiaRocks.com</a><a href="https://www.instagram.com/middle_teacher_syndrome/" target="_blank" rel="noopener">@middle_teacher_syndrome</a></div></footer>
<script>{js}</script>
{ns["SCRIPT"]}
</body>
</html>
"""
assert "\u2014" not in page
if PREVIEW:
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    for f in set(re.findall(r'src="/(covers/[^"]+)"', page)):
        (out / f).parent.mkdir(exist_ok=True); shutil.copy(ROOT / f, out / f)
    shutil.copy(ROOT / "theme-2026.css", out / "theme-2026.css")
    page = re.sub(r'src="/covers/', 'src="covers/', page)
    page = re.sub(r'href="/theme-2026.css[^"]*"', 'href="theme-2026.css"', page).replace('<link rel="icon" href="/favicon.png">\n', "")
    page = re.sub(r'href="/(?!/)', 'href="https://mrsarabiarocks.com/', page)
    page = page.replace("</title>", '</title>\n<meta name="claude:search" content="Draft web page listing short stories for grades 5 to 12, with a ranked top 10, search, grade, genre and literary element filters, and a link to the matching classroom project for each story. Pink, black and white with bold block lettering.">', 1)
else:
    out = ROOT / "short-stories"; out.mkdir(exist_ok=True)
(out / "index.html").write_text(page)
print("stories", total, "| with a unit", ready, "| elements", len(elements), elements)
