"""Builds PDC_Project_Proposal.pdf. Run: python build_proposal.py"""
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (PageBreak, Paragraph, SimpleDocTemplate, Spacer,
                                Table, TableStyle, ListFlowable, ListItem, KeepTogether)

NAVY = colors.HexColor("#1F3A5F")
LIGHT = colors.HexColor("#E8EEF5")
TITLE = "Parallel Image Processing Using Python Multiprocessing"
TEAM = ["Anas Altaf", "Hammad Ansar", "Muhammad Samiullah", "Abu Turab"]

ss = getSampleStyleSheet()
body = ParagraphStyle("body", parent=ss["Normal"], fontName="Times-Roman", fontSize=12,
                      leading=16, alignment=TA_JUSTIFY, spaceAfter=7)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Times-Bold", fontSize=15,
                    textColor=NAVY, spaceBefore=14, spaceAfter=8)
center = ParagraphStyle("c", parent=body, alignment=TA_CENTER)
cell = ParagraphStyle("cell", parent=body, fontSize=11, leading=14, alignment=0, spaceAfter=0)
cellb = ParagraphStyle("cellb", parent=cell, fontName="Times-Bold", textColor=colors.white)


def P(t, s=body):
    return Paragraph(t, s)


def bullets(items):
    return ListFlowable([ListItem(P(i), leftIndent=12) for i in items],
                        bulletType="bullet", start="•", leftIndent=14)


def table(rows, widths):
    data = [[P(c, cellb) for c in rows[0]]] + [[P(c, cell) for c in r] for r in rows[1:]]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#9AA8B8")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFont("Times-Roman", 9)
    c.setFillColor(colors.grey)
    c.drawString(2.5 * cm, 1.4 * cm, "PDC Lab (CSDC-471L) - Project Proposal")
    c.drawRightString(A4[0] - 2.5 * cm, 1.4 * cm, f"Page {doc.page}")
    c.restoreState()


s = []
# ---- Title page
s += [Spacer(1, 1.5 * cm),
      P("<b>NATIONAL UNIVERSITY OF MODERN LANGUAGES (NUML)</b>", ParagraphStyle("u", parent=center, fontSize=15, leading=20)),
      P("Department of Computer Science", center),
      Spacer(1, 1.2 * cm),
      P("Parallel &amp; Distributed Computing - Lab", ParagraphStyle("cn", parent=center, fontSize=14)),
      P("Course Code: CSDC-471L &nbsp;|&nbsp; BSCS-7", center),
      Spacer(1, 1.2 * cm),
      P("<b>PROJECT PROPOSAL</b>", ParagraphStyle("pp", parent=center, fontSize=13, textColor=colors.grey)),
      Spacer(1, 0.3 * cm),
      P(f"<b>{TITLE}</b>", ParagraphStyle("t", parent=center, fontName="Times-Bold", fontSize=22, leading=28, textColor=NAVY)),
      Spacer(1, 1.5 * cm),
      P("<b>Submitted by</b>", center), Spacer(1, 0.2 * cm)]
team_rows = [["Name", "Roll No."]] + [[n, "____________________"] for n in TEAM]
tt = table(team_rows, [7 * cm, 6 * cm])
s += [tt, Spacer(1, 1.2 * cm),
      P("<b>Submitted to:</b> ______________________________", center),
      Spacer(1, 0.3 * cm),
      P("<b>Date of Submission:</b> ____________________", center),
      PageBreak()]

# ---- 1 Introduction
s += [P("1. Introduction", h1),
      P("Most programs are written to run <i>serially</i>: one instruction after another on a single "
        "CPU core. Modern computers, however, have several cores, and a serial program leaves most of "
        "them idle. <b>Parallel computing</b> divides a task into parts that run at the same time on "
        "multiple processing units, which reduces the total execution time."),
      P("A common and simple form of parallelism is <b>data parallelism</b>: the same operation is "
        "applied to many independent data items. When the items do not depend on each other, the "
        "problem is called <i>embarrassingly parallel</i>, because it can be split across workers with "
        "almost no communication between them. Processing a batch of images is a clear example: every "
        "image can be filtered on its own, without information from any other image."),
      P("This project applies the multiprocessing concepts from the lab (Week 5: <i>Multiprocessing for "
        "Parallel Processing</i>) to build a batch image processor in Python, and measures how much "
        "faster it runs in parallel compared with a serial version.")]

# ---- 2 Problem
s += [P("2. Problem Statement", h1),
      P("Applying filters such as grayscale conversion, blurring and edge detection to hundreds of images "
        "takes a long time when the images are processed one by one on a single core. In standard "
        "Python (CPython), using threads does not solve this for CPU-heavy work, because the <b>Global "
        "Interpreter Lock (GIL)</b> allows only one thread to execute Python bytecode at a time. The problem "
        "is therefore: <i>how can a batch of independent images be processed faster by using all the CPU "
        "cores of one machine, and how large is the real speedup?</i>")]

# ---- 3 Objectives
s += [P("3. Objectives", h1),
      bullets(["Implement a <b>serial</b> batch image processor in Python as a baseline.",
               "Implement a <b>parallel</b> version using the Python <font face='Courier'>multiprocessing</font> "
               "module (<font face='Courier'>Pool.map</font>) that distributes images across worker processes.",
               "Measure execution time with 1, 2, 4 and 8 processes on the same image set.",
               "Calculate <b>speedup</b> and <b>efficiency</b>, and compare the results with "
               "<b>Amdahl's Law</b>.",
               "Present the results as tables and graphs, and explain the factors that limit speedup."])]

# ---- 4 Scope
s += [P("4. Scope", h1),
      P("<b>In scope:</b> batch processing of image files on the CPU cores of a single computer; three "
        "filters (grayscale, Gaussian blur, edge detection); serial vs parallel timing; speedup and "
        "efficiency analysis."),
      P("<b>Out of scope:</b> GPU acceleration (CUDA/Numba), distributed execution across several "
        "machines (MPI), a graphical user interface, and real-time video processing. These are noted as "
        "possible future extensions.")]

# ---- 5 Methodology
s += [P("5. Methodology", h1),
      P("<b>5.1 Dataset.</b> A folder of 100 to 200 images of similar resolution, collected from free "
        "image sources. The same set is used for every run so that results are comparable."),
      P("<b>5.2 Image processing function.</b> One function, <font face='Courier'>process_image(path)</font>, "
        "opens an image with the Pillow library, converts it to grayscale, applies a Gaussian blur, "
        "applies edge detection, and saves the result to an output folder. Because the function needs "
        "only its own input file, calls for different images are fully independent."),
      P("<b>5.3 Serial version.</b> A simple loop calls <font face='Courier'>process_image</font> for every "
        "image in order. Its run time is the baseline T<sub>s</sub>."),
      P("<b>5.4 Parallel version.</b> A <font face='Courier'>multiprocessing.Pool</font> with <i>p</i> worker "
        "processes is created, and <font face='Courier'>pool.map(process_image, image_paths)</font> "
        "divides the list of images among the workers. Each worker is a separate process with its own "
        "Python interpreter and its own GIL, so the workers run truly in parallel on different cores. "
        "On Windows, processes are started with the <i>spawn</i> method, so the main code is placed "
        "inside the <font face='Courier'>if __name__ == \"__main__\"</font> block."),
      P("<b>5.5 Measurement.</b> Run time is measured with <font face='Courier'>time.perf_counter()</font> for "
        "p = 1, 2, 4 and 8 processes. Each configuration is run several times and the average is used. "
        "The number of physical and logical cores of the test machine is recorded."),
      P("<b>5.6 Performance metrics.</b>"),
      table([["Metric", "Formula", "Meaning"],
             ["Speedup", "S(p) = T<sub>s</sub> / T<sub>p</sub>", "How many times faster the parallel run is"],
             ["Efficiency", "E(p) = S(p) / p", "How well each process is used (1.0 = ideal)"],
             ["Amdahl's Law", "S(p) = 1 / ((1 - f) + f / p)",
              "Maximum speedup when a fraction f of the work is parallel"]],
            [3.2 * cm, 5.3 * cm, 7.5 * cm]),
      Spacer(1, 6),
      P("Here T<sub>s</sub> is the serial time, T<sub>p</sub> is the parallel time with <i>p</i> processes, "
        "and <i>f</i> is the parallel fraction of the program. Graphs of speedup and efficiency against "
        "the number of processes are drawn with Matplotlib.")]

# ---- 6 Tools
s += [P("6. Tools and Technologies", h1),
      table([["Tool", "Purpose"],
             ["Python 3", "Programming language"],
             ["multiprocessing (standard library)", "Process pool and parallel execution"],
             ["Pillow (PIL)", "Opening, filtering and saving images"],
             ["time (standard library)", "Measuring execution time with perf_counter()"],
             ["Matplotlib", "Speedup and efficiency graphs"],
             ["VS Code / Git", "Code editing and version control"]],
            [7 * cm, 9 * cm])]

# ---- 7 Expected outcomes
s += [P("7. Expected Outcomes", h1),
      bullets(["A working serial and parallel batch image processor.",
               "A clear reduction in execution time as the number of processes increases, up to about "
               "the number of CPU cores of the machine.",
               "Speedup lower than the ideal value <i>p</i>, because of process start-up cost, sending data "
               "between processes, and disk reading and writing, which do not run fully in parallel.",
               "Little or no extra gain beyond the number of cores, which illustrates Amdahl's Law.",
               "A short report with result tables, graphs and discussion."])]

# ---- 8 Timeline
s += [P("8. Timeline", h1),
      table([["Week", "Activity"],
             ["Week 1", "Study multiprocessing and Pillow; collect the image dataset"],
             ["Week 2", "Implement the serial image processor (baseline)"],
             ["Week 3", "Implement the parallel version with multiprocessing.Pool"],
             ["Week 4", "Run benchmarks; calculate speedup and efficiency; draw graphs"],
             ["Week 5", "Write the final report and prepare the presentation and demo"]],
            [3 * cm, 13 * cm])]

# ---- 9 Team
s += [P("9. Team Members and Roles", h1),
      table([["Member", "Responsibility"],
             ["Anas Altaf (Team Lead)", "System design, parallel version with multiprocessing.Pool, integration"],
             ["Hammad Ansar", "Serial baseline and image filter functions (Pillow)"],
             ["Muhammad Samiullah", "Benchmarking, timing, speedup and efficiency graphs"],
             ["Abu Turab", "Dataset collection, testing, documentation and slides"]],
            [5 * cm, 11 * cm])]

# ---- 10 Mapping
s += [P("10. Relevance to the Course", h1),
      table([["Course item", "How the project covers it"],
             ["Week 5: Multiprocessing for Parallel Processing",
              "Core of the project: speeding up independent tasks with multiple processes"],
             ["CLO-1: Apply and implement parallel algorithms",
              "Data-parallel decomposition of an image batch across processes"],
             ["CLO-2: Practice parallel programming tools",
              "Hands-on use of the Python multiprocessing API"],
             ["CLO-3: Work effectively as a team",
              "Four members with defined roles and shared deliverables"]],
            [7 * cm, 9 * cm])]

# ---- 11 Conclusion
s += [P("11. Conclusion", h1),
      P("The project gives a simple and measurable example of parallel computing. By comparing a serial "
        "and a parallel image processor on the same data, the team will show in practice how "
        "multiprocessing uses several CPU cores, how speedup and efficiency are calculated, and why real "
        "speedup stays below the ideal value.")]

# ---- References
s += [P("References", h1)]
refs = ["Lin, C., &amp; Snyder, L. (2008). <i>Principles of Parallel Programming</i>. Pearson Education.",
        "Foster, I. (1995). <i>Designing and Building Parallel Programs: Concepts and Tools for Parallel "
        "Software Engineering</i>. Addison-Wesley.",
        "Amdahl, G. M. (1967). Validity of the single processor approach to achieving large scale "
        "computing capabilities. <i>AFIPS Conference Proceedings</i>, 30, 483-485.",
        "Python Software Foundation. <i>multiprocessing: Process-based parallelism</i>. "
        "https://docs.python.org/3/library/multiprocessing.html",
        "Pillow Documentation. <i>ImageFilter module</i>. https://pillow.readthedocs.io/"]
s += [P(f"[{i}] {r}", ParagraphStyle("ref", parent=body, alignment=0, leftIndent=18, firstLineIndent=-18))
      for i, r in enumerate(refs, 1)]

# keep each heading on the same page as the block after it
merged = []
for x in s:
    if merged and isinstance(merged[-1], Paragraph) and merged[-1].style is h1:
        x = KeepTogether([merged.pop(), x])
    merged.append(x)
s = merged

doc = SimpleDocTemplate("PDC_Project_Proposal.pdf", pagesize=A4, leftMargin=2.5 * cm, rightMargin=2.5 * cm,
                        topMargin=2.2 * cm, bottomMargin=2.2 * cm, title=TITLE,
                        author=", ".join(TEAM), subject="PDC Lab Project Proposal")
doc.build(s, onFirstPage=footer, onLaterPages=footer)
print("built PDC_Project_Proposal.pdf")
