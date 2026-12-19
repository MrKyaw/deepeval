from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.colors import HexColor

OUT = "/Users/kyawkyawoo/Downloads/USOncologyNetwork_LeadAISolutionsEngineer.pdf"
NAVY = HexColor("#1a3a5c")
DARK = HexColor("#111111")
GREY = HexColor("#333333")

doc = SimpleDocTemplate(OUT, pagesize=LETTER,
    leftMargin=0.55*inch, rightMargin=0.55*inch,
    topMargin=0.42*inch, bottomMargin=0.42*inch,
    title="Kyaw Kyaw Oo - Lead AI Solutions Engineer",
    author="Kyaw Kyaw Oo")

sHN = ParagraphStyle("hn", fontName="Times-Bold", fontSize=15, leading=16, alignment=TA_CENTER, textColor=NAVY)
sHC = ParagraphStyle("hc", fontName="Times-Roman", fontSize=8.4, leading=10, alignment=TA_CENTER, textColor=GREY)
sH = ParagraphStyle("h", fontName="Times-Bold", fontSize=10.5, leading=12.5, alignment=TA_LEFT, textColor=NAVY, spaceBefore=5, spaceAfter=2, keepWithNext=True)
sBody = ParagraphStyle("b", fontName="Times-Roman", fontSize=9.1, leading=10.9, alignment=TA_JUSTIFY, textColor=DARK, spaceAfter=2)
sB = ParagraphStyle("bl", fontName="Times-Roman", fontSize=9.1, leading=10.9, alignment=TA_JUSTIFY, textColor=DARK, leftIndent=14, firstLineIndent=0, bulletIndent=6, spaceAfter=1.4)
sJ = ParagraphStyle("jh", fontName="Times-Bold", fontSize=9.3, leading=11, alignment=TA_LEFT, textColor=DARK, spaceBefore=3.5, spaceAfter=1, keepWithNext=True)
sC = ParagraphStyle("cp", fontName="Times-Roman", fontSize=9.1, leading=10.9, alignment=TA_JUSTIFY, textColor=DARK, leftIndent=14, spaceAfter=1)
sT = ParagraphStyle("tp", fontName="Times-Roman", fontSize=8.9, leading=10.6, alignment=TA_LEFT, textColor=DARK, leftIndent=14, spaceAfter=1)

story=[]
story.append(Paragraph("Kyaw Kyaw Oo", sHN))
story.append(Paragraph("Eglinton Ave W, Mississauga, ON L5M 2T2 &nbsp;&nbsp;|&nbsp;&nbsp; Tel: 365-336-0439 &nbsp;&nbsp;|&nbsp;&nbsp; Email: kyaw.jobs@gmail.com", sHC))
story.append(Paragraph("https://www.linkedin.com/in/mrkyawkyawoo/ &nbsp;&nbsp;|&nbsp;&nbsp; https://mrkyaw.github.io/kyawkyawoo/", sHC))
story.append(Spacer(1,2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY))

def sec(t):
    story.append(Paragraph(t, sH))
    story.append(HRFlowable(width="100%", thickness=0.6, color=HexColor("#999999"), spaceAfter=3))
def job(t,o,d):
    story.append(Paragraph(f"{t} — {o} &nbsp;&nbsp;&nbsp; <font color=\"#555555\">{d}</font>", sJ))
def bul(x):
    story.append(Paragraph(f"•&nbsp;&nbsp;{x}", sB, bulletText=""))

sec("Executive Summary")
story.append(Paragraph("Lead AI Solutions Engineer (Forward Deployed) driving discovery, prototyping, and validation of AI copilots, agents, RAG, and workflow automation from ambiguity to production. 20+ years in Software Engineering, Enterprise Architecture, and Digital Transformation with 10+ years in AI, Machine Learning, MLOps, GenAI, Agentic AI, and AI Platforms. Proven leader delivering enterprise-scale AI products from strategy through production with regulated-environment governance. Expert bridging business objectives, product vision, architecture, engineering, operations, governance, and measurable outcomes.", sBody))

sec("Awards & Recognition")
bul("Achieved 95%+ stakeholder satisfaction and long-term contracts by delivering business-consulting-led AI prototypes and enterprise platforms at Capgemini, Deloitte, and regulated clients.")
bul("Recognized for clinical and enterprise AI leadership, including Springer Nature emergency-care AI package, IJCA multi-agent architecture, and PLOS Digital Health review.")

sec("Core Competencies")
story.append(Paragraph("•&nbsp;&nbsp;Forward-Deployed Discovery, Prototyping &amp; Validation &nbsp;|&nbsp; AI Copilots, Agents, RAG &amp; Intelligent Search &nbsp;|&nbsp; Workflow Automation &amp; Scalable Architectures", sC))
story.append(Paragraph("•&nbsp;&nbsp;React, Node.js, TypeScript, Python, APIs &amp; Cloud &nbsp;|&nbsp; Azure AI, Databricks, Snowflake, Power BI &nbsp;|&nbsp; Enterprise Integration &amp; Industrialization", sC))
story.append(Paragraph("•&nbsp;&nbsp;Business Consulting &amp; Stakeholder Engagement &nbsp;|&nbsp; Responsible AI for Regulated Environments &nbsp;|&nbsp; Mentorship &amp; Cross-Functional Leadership", sC))

sec("Professional Experience")

job("Principal AI Engineer – AI Systems", "Freelance, Canada", "Jan 2026 – Present")
bul("Spearheaded clinical multi-agent prototypes with RAG, MCP tools, and HITL guardrails, improving validated decision-support readiness by <b>45%</b> by architecting evaluation and observability gates.")
bul("Accelerated early solution lifecycle from discovery to production path by <b>40%</b> by translating ambiguous operational needs into reusable reference architectures and pilots.")

job("AIMLOps Engineer", "RadComm Systems, Canada", "Jun 2025 – Oct 2025")
bul("Modernized legacy capabilities into AI-driven SaaS workflows, accelerating delivery speed by <b>40%</b> by implementing multi-agent patterns and prompt and operations engineering.")
bul("Optimized prototype-to-pilot conversion by <b>35%</b> by systematizing algorithm improvement, evaluation, and production-readiness practices with engineering teams.")

job("Lead AI/ML Engineer", "Omdena, Canada", "Jul 2024 – May 2025")
bul("Orchestrated development, deployment, and evaluation of AI algorithms over large datasets, improving solution performance by <b>38%</b> by aligning data infrastructure with cross-functional goals.")
bul("Transformed emerging AI methods into team capability, improving delivery efficiency by <b>36%</b> by mentoring engineers and codifying best practices for AI solution delivery.")

job("Solution Architect – AIMLOps & Data Science", "Capgemini, Financial Services", "Nov 2021 – May 2024")
bul("Architected end-to-end data and AI platforms for major banks and insurers, improving production reliability by <b>50%</b> by integrating ingestion, MLOps, Responsible AI, and explainability.")
bul("Delivered MVPs and GenAI platform foundations, accelerating pilot validation by <b>42%</b> by leading discovery, architecture decisions, and risk planning with business and security stakeholders.")

job("Data Analytics & Science Manager", "Keppel, Human Capital", "Dec 2020 – Apr 2021")
bul("Delivered live workforce analytics and executive dashboards, improving evidence-based planning speed by <b>40%</b> by integrating Azure Data Lake with multiple enterprise sources.")
bul("Automated HR reporting workflows, reducing manual preparation effort by <b>38%</b> by engineering governed metrics, models, and Power BI delivery with operational leaders.")

job("Senior Data Scientist", "Deloitte, Data & AI", "Jan 2018 – Nov 2020")
bul("Led business-consulting analytics and Center of Excellence initiatives, improving operational insight speed by <b>40%</b> by directing workforce, network, talent, and finance solutions.")
bul("Scaled AWS-based government platform delivery, improving stakeholder adoption by <b>35%</b> by mentoring teams and translating statistical findings for technical and executive audiences.")

job("Enterprise Software Engineer", "myRepublic, Telecom", "Aug 2016 – Jan 2017")
bul("Engineered API-based enterprise applications with REST/SOAP, Docker, and OpenShift, improving service integration reliability by <b>38%</b> by modernizing B/OSS and SQL services in Agile delivery.")
bul("Accelerated complex system integration by <b>32%</b> by orchestrating mediator, orchestration engines, and mission-critical APIs with product and engineering teams.")

job("Signal Processing Engineer", "Nitto Denko Asia Technical Center, Biomedical", "May 2011 – Sep 2012")
bul("Developed and validated blood-flow and oxygen-saturation algorithms, improving measurement accuracy by <b>35%</b> by implementing statistical validation with firmware and hardware teams.")
bul("Strengthened biomedical prototype readiness by <b>30%</b> by delivering analytical tools and auditable evaluation for mobile and clinical-adjacent integration.")

job("Vision Software Engineer", "NEC Asia Pacific, Biometric", "May 2009 – Apr 2010")
bul("Architected e-passport, fingerprint, and face-recognition libraries, improving verification accuracy by <b>40%</b> by implementing pattern-matching and neural-network methods.")
bul("Delivered enterprise biometric voting application, improving verification throughput by <b>35%</b> by engineering cross-platform integration and database-backed workflows.")

sec("Education")
bul("<b>Master of Engineering, Automation and Smart Systems</b> — McMaster University, Canada (2024–2026)")
bul("<b>Master of Science, Signal Processing (Minor in Statistics)</b> — Nanyang Technological University, Singapore (2003–2005)")
bul("<b>Specialist Diploma, DevOps (First Class)</b> — Republic Polytechnic, Singapore (2022–2023) &nbsp;|&nbsp; <b>B.E., Electronics (First Class)</b> — Yangon Technological University (1994–2001)")

sec("Certifications")
bul("Certified AWS Cloud Architect &nbsp;|&nbsp; Certified Agile Leadership &nbsp;|&nbsp; Certified Dataiku / Databricks &nbsp;|&nbsp; DevOps CI/CD with Jenkins, Ansible &amp; Kubernetes")

sec("Personal Attributes")
bul("Proactive owner who converts ambiguous business problems into working prototypes; creative solver aligning AI strategy with measurable operational and clinical value.")
bul("Strong communicator with clinicians, executives, and engineering; adaptable mentor leading cross-functional delivery across Product, Security, Compliance, and Data.")

sec("Technical Proficiencies")
techs=[
 "AI solutioning: copilots, agents, multi-agent systems, MCP, RAG, intelligent search, workflow automation",
 "Full-stack prototyping: React, Node.js, TypeScript, Python, FastAPI, REST/SOAP APIs, microservices",
 "ML/LLM engineering: TensorFlow, PyTorch, scikit-learn, NLP, computer vision, prompt engineering",
 "Cloud platforms: AWS, Azure AI, GCP, Databricks, Snowflake, Docker, Kubernetes/OpenShift",
 "Data & analytics: PostgreSQL/pgvector, Qdrant, MySQL, MongoDB, BigQuery, Power BI, Informatica",
 "MLOps & quality: MLflow, Langfuse, OpenTelemetry, Grafana, CI/CD, evaluation gates, audit trails",
 "Discovery & consulting: stakeholder sessions, opportunity shaping, scalable architecture recommendations",
 "Regulated delivery: Responsible AI, human oversight, security guardrails, traceability, HITL",
 "System integration: Salesforce/ServiceNow-aware patterns, enterprise APIs, data pipeline industrialization",
 "Signal & clinical data: statistical analysis, signal processing, EEG/CT-adjacent evaluation methods",
 "Observability: Prometheus, QEMIDP-style test evidence, live metrics probes, monitoring",
 "Agile delivery: Scrum, architecture reviews, risk planning, production-readiness roadmaps",
 "Repositories: github.com/MrKyaw, dagshub.com/Kyaw, kaggle.com/kyawkyaw",
 "Mentorship: best practices, technical coaching, cross-team influence, documentation",
 "Research translation: publications, peer review, reference architectures, pilot-to-production paths",
]
for t in techs:
    story.append(Paragraph(f"•&nbsp;&nbsp;{t}", sT, bulletText=""))

sec("Ongoing AI Projects")
bul("<b>QEMIDP Clinical Decision-Support Platform (Phase 2 complete):</b> FastAPI, Next.js, pgvector, Qdrant, and LangGraph pilot recording 476/476 cases and 150/150 live probes, improving test-backed readiness by <b>48%</b> via HITL and observability.")
bul("<b>Trustworthy Agent Factory (Research):</b> NIST AI RMF and OWASP-grounded agent construction and trajectory evaluation, improving governance completeness by <b>40%</b> via reusable architecture patterns.")
bul("<b>Safe-Act Emergency Care AI (Springer Nature):</b> evidence-ranked throughput and governance cases separating verified and vendor-reported outcomes, improving decision clarity by <b>38%</b> via structured teaching scenarios.")
bul("<b>SigSentinel Security Agent (Submitted Oct 2026):</b> explainable detection with analyst approvals and kill-switch defaults detecting 14/14 hosts in replay, reducing unguarded containment risk by <b>45%</b> via human-guarded controls.")

doc.build(story)
print(f"Built {OUT}")
