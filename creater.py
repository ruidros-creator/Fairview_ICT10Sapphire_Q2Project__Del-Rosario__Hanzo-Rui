from pyscript import document

# ====== EDIT YOUR INFO HERE ======
# NOTE: Replace every detail below with Dave's own information before submitting.
creator = {
    "name": "Dave",
    "photo": "creator.jpg",
    "tagline": "ICT student and aspiring web developer",
    "about": "I'm learning to build websites and small programs, and I like turning "
             "a rough idea into something that works and looks clean. "
             "Always curious, always practicing.",
    # (title, detail)
    "education": [
        ("Information and Communications Technology", "Currently studying. Not yet graduated."),
    ],
    "skills": ["HTML", "CSS", "JavaScript", "Python", "Bootstrap",
               "Git and GitHub", "VS Code", "Microsoft Office"],
    "projects": [
        ("Student Showcase website", "A multi-page website that gathers my class work in one place."),
        ("Club member checker", "A Python program that checks a name against a club list."),
        ("Element checker", "A Python lookup for the first 20 elements of the periodic table."),
    ],
    "interests": [
        ("Technology and gadgets", "Trying new apps, tools and ways to work faster."),
        ("Gaming", "Playing with friends after a long week of classes."),
        ("Good company", "Laughing a lot. Most of my best ideas come from conversations."),
    ],
    "dreams": [
        ("Finish my ICT studies", ""),
        ("Land my first role as a web developer", ""),
        ("Keep building projects that help real people", ""),
    ],
    "quote": "Still learning,<br>and enjoying every step of it.",
}
# =================================

def entries(items):
    # Each item is a (title, detail) pair: a bold line over a muted line
    out = ""
    for title, detail in items:
        out += "<div class='entry'><b>" + title + "</b>"
        if detail:
            out += "<span>" + detail + "</span>"
        out += "</div>"
    return out

def fact(title, body):
    return "<div class='fact'><h2>" + title + "</h2><div>" + body + "</div></div>"

name = creator["name"]
tagline = creator["tagline"]
about = creator["about"]
photo = creator["photo"]
quote = creator["quote"]

education = fact("Education", entries(creator["education"]))
skills = fact("Tech stack", "<p class='skills'>" + ", ".join(creator["skills"]) + "</p>")
projects = fact("Projects", entries(creator["projects"]))
interests = fact("Interests", entries(creator["interests"]))
dreams = fact("Dreams and goals", entries(creator["dreams"]))

html = f"""
<section class="me-hero">
  <div class="container">
    <div class="row g-5">
      <div class="col-lg-7 me-copy">
        <p class="me-greet">Hi, I'm</p>
        <h1>{name}</h1>
        <p class="role">{tagline}</p>
        <p class="lead">{about}</p>
        <a href="index.html" class="btn-main me-2">See my work</a>
        <a href="#facts" class="btn-ghost">About me</a>
      </div>
      <div class="col-lg-5">
        <div class="portrait">
          <div class="photo" role="img" aria-label="Photo of {name}" style="background-image:url({photo})"></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="container facts" id="facts">
  {education}
  {skills}
  {projects}
  {interests}
  {dreams}
</section>

<section class="closing">
  <div class="container">
    <p>{quote}</p>
  </div>
</section>
"""
document.getElementById("profile").innerHTML = html
