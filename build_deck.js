const pptxgen = require("pptxgenjs");
const { applyTheme } = require("C:/Users/anas/.claude/skills/synced/2ad2c05f-2e3f-478c-9802-912fc1e72196_b491e925-0d95-450d-8cdf-c00b2acb16cc/pptx/scripts/apply_theme.js");

const OUT = "C:/Users/anas/Desktop/development/pdc-project/PDC_Project_Presentation.pptx";
const THEME = {
  name: "PDC Cores", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: {
    dk1: "1E2433", lt1: "FFFFFF", dk2: "14213D", lt2: "F2F4F8",
    accent1: "14213D", accent2: "F29E38", accent3: "2A9D8F", accent4: "8D99AE",
    accent5: "E63946", accent6: "457B9D", hlink: "457B9D", folHlink: "8D99AE",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Parallel Image Processing Using Python Multiprocessing";
pres.author = "Anas Altaf, Hammad Ansar, Muhammad Samiullah, Abu Turab";
const C = pres.SchemeColor;

pres.defineSlideMaster({
  title: "DARK", background: { color: C.text2 },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.2, w: 8.8, h: 1.6,
    fontSize: 36, bold: true, color: C.background1, valign: "bottom", align: "left", margin: 0 }, text: "" } }],
});
pres.defineSlideMaster({
  title: "CONTENT", background: { color: C.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.75,
      fontSize: 30, bold: true, color: C.text2, valign: "middle", margin: 0 }, text: "" } },
    { text: { text: "PDC Lab (CSDC-471L)  |  Parallel Image Processing", options: {
      x: 0.5, y: 5.2, w: 6, h: 0.3, fontSize: 10, color: C.accent4, margin: 0 } } },
  ],
  slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: C.accent4, align: "right" },
});

let sec = "";
function slide(master, title, notes, section) {
  if (section) { pres.addSection({ title: section }); sec = section; }
  const s = pres.addSlide({ masterName: master, sectionTitle: sec });
  s.addText(title, { placeholder: "title" });
  s.addNotes(notes);
  return s;
}
const T = (s, text, o) => s.addText(text, Object.assign({ isTextBox: true, fontSize: 14, color: C.text1, valign: "top" }, o));
const box = (s, o, name) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, Object.assign({ rectRadius: 0.08, line: { type: "none" }, objectName: name }, o));
// motif: small rounded "core" square
const core = (s, x, y, on, size = 0.32) => box(s, { x, y, w: size, h: size, rectRadius: 0.05, fill: { color: on ? C.accent2 : C.accent4, transparency: on ? 0 : 55 } }, "core");

// 1 Title -------------------------------------------------------------
{
  const s = slide("DARK", "Parallel Image Processing Using Python Multiprocessing",
    "Presenter: Anas Altaf. Assalam o Alaikum. We are presenting our PDC lab project proposal. Our project is Parallel Image Processing using Python Multiprocessing. It is based on Week 5 of our lab outline: Multiprocessing for Parallel Processing. I will introduce the team and the background, then each member will present their part.",
    "Introduction");
  for (let i = 0; i < 8; i++) core(s, 0.6 + i * 0.42, 0.7, i < 4);
  T(s, "Project Proposal  |  Parallel & Distributed Computing Lab (CSDC-471L)", { x: 0.6, y: 2.95, w: 8.8, h: 0.4, fontSize: 16, color: C.accent2, margin: 0 });
  T(s, "Anas Altaf  •  Hammad Ansar  •  Muhammad Samiullah  •  Abu Turab", { x: 0.6, y: 3.6, w: 8.8, h: 0.4, fontSize: 16, color: C.background1, margin: 0 });
  T(s, "National University of Modern Languages (NUML)  |  BSCS-7", { x: 0.6, y: 4.6, w: 8.8, h: 0.35, fontSize: 12, color: C.accent4, margin: 0 });
}

// 2 Intro: serial vs parallel -----------------------------------------
{
  const s = slide("CONTENT", "Serial vs Parallel Computing",
    "Presenter: Anas Altaf. A serial program runs one task after another on one core. A parallel program splits the work so several cores run at the same time. Our project uses data parallelism: the same operation on many independent images. Because the images do not depend on each other, the problem is called embarrassingly parallel.");
  box(s, { x: 0.5, y: 1.3, w: 4.3, h: 3.6, fill: { color: C.background2 } }, "serial card");
  box(s, { x: 5.2, y: 1.3, w: 4.3, h: 3.6, fill: { color: C.background2 } }, "parallel card");
  T(s, "Serial", { x: 0.8, y: 1.45, w: 3.7, h: 0.45, fontSize: 20, bold: true, color: C.text2, margin: 0 });
  T(s, "Parallel", { x: 5.5, y: 1.45, w: 3.7, h: 0.45, fontSize: 20, bold: true, color: C.text2, margin: 0 });
  // serial: one lane of 8 tasks
  T(s, "Core 1", { x: 0.8, y: 2.1, w: 0.7, h: 0.3, fontSize: 11, color: C.accent4, margin: 0 });
  for (let i = 0; i < 8; i++) core(s, 1.5 + i * 0.38, 2.08, true);
  // parallel: four lanes of 2 tasks
  for (let r = 0; r < 4; r++) {
    T(s, `Core ${r + 1}`, { x: 5.5, y: 2.1 + r * 0.42, w: 0.7, h: 0.3, fontSize: 11, color: C.accent4, margin: 0 });
    for (let i = 0; i < 2; i++) core(s, 6.2 + i * 0.38, 2.08 + r * 0.42, true);
  }
  T(s, "One task after another on a single core. Total time = sum of all tasks.", { x: 0.8, y: 3.85, w: 3.7, h: 0.9, fontSize: 14, margin: 0 });
  T(s, "Work split across cores that run at the same time. Same 8 tasks finish in about a quarter of the time.", { x: 5.5, y: 3.85, w: 3.7, h: 0.9, fontSize: 14, margin: 0 });
}

// 3 Problem ------------------------------------------------------------
{
  const s = slide("CONTENT", "Problem Statement",
    "Presenter: Anas Altaf. Applying filters to hundreds of images one by one is slow. A normal Python script uses only one core, so on an 8-core machine 7 cores stay idle. Threads do not fix this for CPU-heavy work because of the Global Interpreter Lock. Our question: how much faster can we process the same batch by using all cores?");
  T(s, "Example: an 8-core CPU running a normal Python script", { x: 0.5, y: 1.3, w: 4.2, h: 0.4, fontSize: 14, italic: true, color: C.accent6, margin: 0 });
  for (let r = 0; r < 2; r++) for (let i = 0; i < 4; i++) core(s, 0.7 + i * 0.95, 1.95 + r * 0.95, r === 0 && i === 0, 0.75);
  T(s, "1 core busy, 7 cores idle", { x: 0.5, y: 3.95, w: 4.2, h: 0.4, fontSize: 16, bold: true, color: C.text2, margin: 0 });
  box(s, { x: 5.2, y: 1.3, w: 4.3, h: 3.5, fill: { color: C.background2 } }, "problem card");
  T(s, [
    { text: "Hundreds of images, filtered one by one, take a long time.", options: { bullet: true, breakLine: true } },
    { text: "Python threads do not help CPU-heavy work: the GIL lets only one thread run Python code at a time.", options: { bullet: true, breakLine: true } },
    { text: "Question: how much faster is the same batch when we use all cores?", options: { bullet: true, bold: true } },
  ], { x: 5.45, y: 1.5, w: 3.85, h: 3.1, fontSize: 15, paraSpaceAfter: 10 });
}

// 4 Objectives ---------------------------------------------------------
{
  const s = slide("CONTENT", "Objectives",
    "Presenter: Hammad Ansar. We have four objectives. First, build a serial image processor as our baseline. Second, build a parallel version with multiprocessing Pool. Third, measure the time with 1, 2, 4 and 8 processes. Fourth, calculate speedup and efficiency and compare with Amdahl's Law.",
    "Project Design");
  const items = [
    ["1", "Serial baseline", "Batch image processor that handles one image at a time"],
    ["2", "Parallel version", "Same work spread over worker processes with multiprocessing.Pool"],
    ["3", "Benchmark", "Measure run time with 1, 2, 4 and 8 processes on the same images"],
    ["4", "Analyse", "Calculate speedup and efficiency, compare with Amdahl's Law"],
  ];
  items.forEach(([n, h, d], k) => {
    const x = 0.5 + (k % 2) * 4.6, y = 1.3 + Math.floor(k / 2) * 1.85;
    box(s, { x, y, w: 4.4, h: 1.6, fill: { color: C.background2 } }, `objective ${n}`);
    s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: y + 0.3, w: 0.6, h: 0.6, fill: { color: C.accent2 }, line: { type: "none" }, objectName: `badge ${n}` });
    T(s, n, { x: x + 0.25, y: y + 0.3, w: 0.6, h: 0.6, fontSize: 20, bold: true, color: C.text2, align: "center", valign: "middle", margin: 0 });
    T(s, h, { x: x + 1.05, y: y + 0.25, w: 3.15, h: 0.4, fontSize: 18, bold: true, color: C.text2, margin: 0 });
    T(s, d, { x: x + 1.05, y: y + 0.7, w: 3.15, h: 0.75, fontSize: 14, margin: 0 });
  });
}

// 5 Why multiprocessing ------------------------------------------------
{
  const s = slide("CONTENT", "Why Processes, Not Threads",
    "Presenter: Hammad Ansar. In standard Python, the Global Interpreter Lock lets only one thread execute Python bytecode at a time. So threads are good for waiting on input and output, but not for heavy computation. Multiprocessing starts separate processes. Each one has its own interpreter and its own GIL, so they really run in parallel on different cores. The cost is that starting processes and sending data between them takes some time.");
  const cols = [
    ["Threads (threading)", C.accent4, ["Share one Python interpreter", "GIL: one thread runs Python code at a time", "Good for waiting on files or network", "No real speedup for CPU-heavy filters"]],
    ["Processes (multiprocessing)", C.accent3, ["Each process has its own interpreter and GIL", "Run truly in parallel on different cores", "Good for CPU-heavy work like image filters", "Cost: process start-up and data transfer"]],
  ];
  cols.forEach(([h, col, pts], k) => {
    const x = 0.5 + k * 4.6;
    box(s, { x, y: 1.3, w: 4.4, h: 0.6, fill: { color: col } }, `${h} header`);
    T(s, h, { x: x + 0.2, y: 1.3, w: 4.0, h: 0.6, fontSize: 18, bold: true, color: C.background1, valign: "middle", margin: 0 });
    box(s, { x, y: 2.0, w: 4.4, h: 2.9, fill: { color: C.background2 } }, `${h} body`);
    T(s, pts.map((p, i) => ({ text: p, options: { bullet: true, breakLine: i < pts.length - 1 } })),
      { x: x + 0.2, y: 2.15, w: 4.0, h: 2.6, fontSize: 15, paraSpaceAfter: 10 });
  });
}

// 6 Architecture ---------------------------------------------------------
{
  const s = slide("CONTENT", "System Architecture",
    "Presenter: Hammad Ansar. The main process reads the list of image paths from the input folder. It creates a Pool of worker processes and calls pool.map. The Pool divides the list among the workers. Each worker runs process_image on its images: grayscale, Gaussian blur and edge detection, then saves the result to the output folder. The main process waits for all workers and records the total time.");
  const node = (x, y, w, h, title, sub, fill, txt, name) => {
    box(s, { x, y, w, h, fill: { color: fill } }, name);
    T(s, [{ text: title, options: { bold: true, fontSize: 15, breakLine: true } }, { text: sub, options: { fontSize: 11 } }],
      { x, y, w, h, color: txt, align: "center", valign: "middle", margin: 0.05 });
  };
  const arrow = (x1, y1, x2, y2) => s.addShape(pres.shapes.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1) || 0.001, h: Math.abs(y2 - y1) || 0.001,
    flipV: y2 < y1, line: { color: HEX.accent4, width: 1.5, endArrowType: "triangle" }, objectName: "arrow" });
  node(0.5, 2.45, 1.6, 1.0, "Input folder", "100-200 images", C.background2, C.text2, "input");
  node(2.6, 2.3, 1.9, 1.3, "Main process", "Pool(p).map(...)", C.text2, C.background1, "main");
  const wy = [1.3, 2.25, 3.2, 4.15];
  wy.forEach((y, i) => {
    node(5.2, y, 2.0, 0.75, `Worker ${i + 1}`, "grayscale + blur + edges", C.accent2, C.text2, `worker ${i + 1}`);
    arrow(4.5, 2.95, 5.2, y + 0.375);
    arrow(7.2, y + 0.375, 7.9, 2.95);
  });
  node(7.9, 2.45, 1.6, 1.0, "Output folder", "processed images", C.background2, C.text2, "output");
  arrow(2.1, 2.95, 2.6, 2.95);
}

// 7 Methodology ---------------------------------------------------------
{
  const s = slide("CONTENT", "Methodology",
    "Presenter: Muhammad Samiullah. Our method has five steps. We collect one fixed set of images. We write one function, process_image, that applies the three filters. We run it in a simple loop to get the serial time. Then we run the same function with Pool.map using 1, 2, 4 and 8 processes. Each test is repeated several times and we take the average. Finally we calculate speedup and efficiency and draw graphs. On Windows the main code must be inside if __name__ == main, because processes are started with the spawn method.",
    "Method and Metrics");
  const steps = [
    ["Dataset", "Fixed set of 100-200 images"],
    ["Filter function", "process_image(): grayscale, blur, edges"],
    ["Serial run", "Simple loop gives baseline time Ts"],
    ["Parallel runs", "Pool.map with p = 1, 2, 4, 8"],
    ["Analyse", "Average times, speedup, efficiency, graphs"],
  ];
  steps.forEach(([h, d], k) => {
    const x = 0.5 + k * 1.84;
    s.addShape(pres.shapes.OVAL, { x: x + 0.5, y: 1.35, w: 0.65, h: 0.65, fill: { color: k === 3 ? C.accent2 : C.text2 }, line: { type: "none" }, objectName: `step ${k + 1}` });
    T(s, String(k + 1), { x: x + 0.5, y: 1.35, w: 0.65, h: 0.65, fontSize: 20, bold: true, align: "center", valign: "middle", color: k === 3 ? C.text2 : C.background1, margin: 0 });
    if (k < 4) s.addShape(pres.shapes.LINE, { x: x + 1.25, y: 1.675, w: 1.24, h: 0, line: { color: HEX.accent4, width: 1.5, endArrowType: "triangle" }, objectName: "flow arrow" });
    box(s, { x, y: 2.25, w: 1.66, h: 1.75, fill: { color: C.background2 } }, `step card ${k + 1}`);
    T(s, h, { x: x + 0.1, y: 2.35, w: 1.46, h: 0.45, fontSize: 15, bold: true, color: C.text2, margin: 0, align: "center" });
    T(s, d, { x: x + 0.1, y: 2.85, w: 1.46, h: 1.05, fontSize: 13, margin: 0, align: "center" });
  });
  T(s, [{ text: "Windows note: ", options: { bold: true } }, { text: "processes start with the spawn method, so the main code goes inside  if __name__ == \"__main__\":" }],
    { x: 0.5, y: 4.3, w: 9, h: 0.5, fontSize: 13, color: C.accent6, margin: 0 });
}

// 8 Metrics --------------------------------------------------------------
{
  const s = slide("CONTENT", "Performance Metrics",
    "Presenter: Muhammad Samiullah. We use three measures. Speedup is the serial time divided by the parallel time. Efficiency is speedup divided by the number of processes; 1 means every process is fully used. Amdahl's Law gives the maximum speedup when only a fraction f of the program can run in parallel. For example, if f is 0.95, then even with infinite processes the speedup cannot pass 20.");
  const m = [
    ["Speedup", "S(p) = Ts / Tp", "How many times faster the parallel run is than the serial run"],
    ["Efficiency", "E(p) = S(p) / p", "How well each process is used. 1.0 means ideal use"],
    ["Amdahl's Law", "S(p) = 1 / ((1 − f) + f/p)", "Upper limit on speedup when only fraction f of the work is parallel"],
  ];
  m.forEach(([h, f, d], k) => {
    const x = 0.5 + k * 3.07;
    box(s, { x, y: 1.3, w: 2.9, h: 3.0, fill: { color: C.background2 } }, `${h} card`);
    T(s, h, { x: x + 0.2, y: 1.45, w: 2.5, h: 0.45, fontSize: 18, bold: true, color: C.text2, margin: 0 });
    box(s, { x: x + 0.2, y: 2.0, w: 2.5, h: 0.7, fill: { color: C.text2 } }, `${h} formula`);
    T(s, f, { x: x + 0.2, y: 2.0, w: 2.5, h: 0.7, fontSize: 14, bold: true, color: C.accent2, align: "center", valign: "middle", margin: 0 });
    T(s, d, { x: x + 0.2, y: 2.9, w: 2.5, h: 1.3, fontSize: 14, margin: 0 });
  });
  T(s, "Ts = serial time,  Tp = parallel time with p processes,  f = parallel fraction of the program", { x: 0.5, y: 4.5, w: 9, h: 0.4, fontSize: 12, italic: true, color: C.accent6, margin: 0 });
}

// 9 Tools ------------------------------------------------------------------
{
  const s = slide("CONTENT", "Tools and Technologies",
    "Presenter: Muhammad Samiullah. Everything is in Python 3. The multiprocessing and time modules come with Python. Pillow handles opening, filtering and saving images. Matplotlib draws the speedup and efficiency graphs. We use VS Code and Git to write and share the code. No GPU or cluster is needed, so it runs on any laptop.");
  const tools = [
    ["Py", "Python 3", "Programming language"],
    ["MP", "multiprocessing", "Process pool, parallel map"],
    ["PIL", "Pillow", "Open, filter, save images"],
    ["t", "time.perf_counter", "Accurate run-time measurement"],
    ["Plot", "Matplotlib", "Speedup and efficiency graphs"],
    ["Git", "VS Code + Git", "Editing and version control"],
  ];
  tools.forEach(([b, h, d], k) => {
    const x = 0.5 + (k % 3) * 3.07, y = 1.3 + Math.floor(k / 3) * 1.75;
    box(s, { x, y, w: 2.9, h: 1.55, fill: { color: C.background2 } }, `${h} tile`);
    s.addShape(pres.shapes.OVAL, { x: x + 0.2, y: y + 0.42, w: 0.72, h: 0.72, fill: { color: k % 2 ? C.accent3 : C.text2 }, line: { type: "none" }, objectName: `${h} badge` });
    T(s, b, { x: x + 0.2, y: y + 0.42, w: 0.72, h: 0.72, fontSize: 12, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0 });
    T(s, h, { x: x + 1.05, y: y + 0.35, w: 1.75, h: 0.4, fontSize: 15, bold: true, color: C.text2, margin: 0 });
    T(s, d, { x: x + 1.05, y: y + 0.78, w: 1.75, h: 0.6, fontSize: 12, margin: 0 });
  });
}

// 10 Timeline + roles --------------------------------------------------------
{
  const s = slide("CONTENT", "Timeline and Team Roles",
    "Presenter: Abu Turab. We plan five weeks. Week 1 study and dataset, week 2 serial version, week 3 parallel version, week 4 benchmarks and graphs, week 5 report and demo. Roles: Anas leads and builds the parallel version, Hammad builds the serial baseline and filters, Samiullah does benchmarking and graphs, and I handle the dataset, testing and documentation.",
    "Plan and Outcomes");
  const weeks = ["Study + collect dataset", "Serial baseline", "Parallel version (Pool)", "Benchmarks + graphs", "Report + demo"];
  weeks.forEach((w, k) => {
    const y = 1.3 + k * 0.72;
    box(s, { x: 0.5, y, w: 1.0, h: 0.55, fill: { color: k === 2 ? C.accent2 : C.text2 } }, `week ${k + 1}`);
    T(s, `Week ${k + 1}`, { x: 0.5, y, w: 1.0, h: 0.55, fontSize: 13, bold: true, color: k === 2 ? C.text2 : C.background1, align: "center", valign: "middle", margin: 0 });
    T(s, w, { x: 1.65, y, w: 2.9, h: 0.55, fontSize: 14, valign: "middle", margin: 0 });
  });
  const head = { bold: true, color: HEX.lt1, fill: { color: HEX.dk2 } };
  const rows = [
    [{ text: "Member", options: head }, { text: "Role", options: head }],
    ["Anas Altaf (Lead)", "Design, parallel Pool version, integration"],
    ["Hammad Ansar", "Serial baseline, image filters"],
    ["Muhammad Samiullah", "Benchmarking, speedup graphs"],
    ["Abu Turab", "Dataset, testing, documentation"],
  ];
  s.addTable(rows, { x: 4.8, y: 1.3, w: 4.7, colW: [1.9, 2.8], fontSize: 13, color: HEX.dk1,
    border: { type: "solid", pt: 0.75, color: "C9CFD9" }, fill: { color: HEX.lt2 }, rowH: 0.62, valign: "middle", objectName: "roles table" });
}

// 11 Expected outcomes (theory chart) ---------------------------------------------
{
  const s = slide("CONTENT", "Expected Outcomes",
    "Presenter: Abu Turab. This chart is theory, not our results. The straight line is ideal speedup, equal to the number of processes. The lower line is Amdahl's Law if 95 percent of the work is parallel. We expect our real results to stay below the ideal line, because of process start-up, data transfer and disk input and output. We also expect little gain beyond the number of physical cores. Real numbers will come after we build and test the project.");
  const ps = ["1", "2", "4", "8"];
  const amd = [1, 2, 4, 8].map(p => +(1 / (0.05 + 0.95 / p)).toFixed(2));
  s.addChart(pres.charts.LINE, [
    { name: "Ideal speedup (S = p)", labels: ps, values: [1, 2, 4, 8] },
    { name: "Amdahl's Law, f = 0.95", labels: ps, values: amd },
  ], { x: 0.5, y: 1.2, w: 5.2, h: 3.75, chartColors: [HEX.accent4, HEX.accent2], lineSize: 3, lineDataSymbolSize: 8,
    showTitle: true, title: "Theoretical speedup (not measured)", titleFontSize: 13, titleColor: HEX.dk2, titleFontFace: "+mn-lt",
    showLegend: true, legendPos: "b", legendFontSize: 11, legendFontFace: "+mn-lt",
    catAxisTitle: "Processes (p)", showCatAxisTitle: true, catAxisTitleFontSize: 11, catAxisLabelColor: HEX.dk1, catAxisLabelFontFace: "+mn-lt",
    valAxisTitle: "Speedup", showValAxisTitle: true, valAxisTitleFontSize: 11, valAxisLabelColor: HEX.dk1, valAxisLabelFontFace: "+mn-lt",
    valAxisMinVal: 0, valAxisMaxVal: 9, valGridLine: { color: "E1E5EC", size: 0.5 }, catGridLine: { style: "none" }, objectName: "speedup chart" });
  box(s, { x: 6.0, y: 1.2, w: 3.5, h: 3.75, fill: { color: C.background2 } }, "outcomes card");
  T(s, [
    { text: "Working serial and parallel image processor", options: { bullet: true, breakLine: true } },
    { text: "Run time drops as processes increase, up to the core count", options: { bullet: true, breakLine: true } },
    { text: "Speedup below ideal: start-up, data transfer, disk I/O", options: { bullet: true, breakLine: true } },
    { text: "Report with real tables and graphs", options: { bullet: true } },
  ], { x: 6.2, y: 1.4, w: 3.1, h: 3.4, fontSize: 14, paraSpaceAfter: 10 });
}

// 12 Conclusion ----------------------------------------------------------------
{
  const s = slide("DARK", "Thank You  |  Questions?",
    "Presenter: Abu Turab. To conclude: our project is a simple and measurable example of parallel computing. By comparing serial and parallel image processing on the same data, we will show how multiprocessing uses several CPU cores, how speedup and efficiency are calculated, and why real speedup stays below the ideal. Thank you. We are happy to take your questions.");
  for (let i = 0; i < 8; i++) core(s, 0.6 + i * 0.42, 0.7, true);
  T(s, [
    { text: "Simple, measurable example of parallel computing", options: { bullet: true, breakLine: true } },
    { text: "Serial vs parallel on the same images shows real speedup", options: { bullet: true, breakLine: true } },
    { text: "Covers Week 5 multiprocessing and CLO-1, CLO-2, CLO-3", options: { bullet: true } },
  ], { x: 0.6, y: 3.05, w: 8.8, h: 1.4, fontSize: 16, color: C.background1, paraSpaceAfter: 8 });
  T(s, "Anas Altaf  •  Hammad Ansar  •  Muhammad Samiullah  •  Abu Turab", { x: 0.6, y: 4.7, w: 8.8, h: 0.35, fontSize: 12, color: C.accent4, margin: 0 });
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})();
