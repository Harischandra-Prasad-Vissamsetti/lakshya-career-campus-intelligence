"""Lakshya knowledge base: skills, careers, interview bank, admission data (compact DSL, parsed at import)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lakshya_vocab import INTERESTS, SUBJECTS

RES = {"Programming": "freeCodeCamp, NPTEL / SWAYAM and official documentation", "Web": "The Odin Project, freeCodeCamp and MDN Web Docs",
 "Data & AI": "Kaggle Learn, Coursera (audit) and NPTEL", "Cloud & Security": "AWS / Microsoft Learn / Google Cloud Skills Boost free tiers, TryHackMe",
 "Core CS": "CS50, NPTEL and GeeksforGeeks practice sets", "Design": "Figma Learn, Google UX Design course (audit) and Behance case studies",
 "Electronics": "NPTEL electronics courses and Arduino project hub", "Business": "NPTEL / SWAYAM management courses, HubSpot Academy",
 "Finance": "ICAI / NSE Academy free material and NPTEL accounting courses", "Health": "NPTEL life-science courses, WHO / Indian Red Cross first-aid modules",
 "Engineering": "NPTEL core engineering courses and NPTEL lab videos", "Law & Gov": "NCERT, Laxmikanth Indian Polity, official bare acts",
 "Education": "SWAYAM education courses, DIKSHA, NCERT", "Media": "Google News Initiative, YouTube Creator Academy",
 "Languages": "Duolingo, British Council LearnEnglish, Spoken-language courses on SWAYAM", "Soft": "Coursera (audit), Toastmasters resources, SWAYAM soft-skills modules",
 "Trades": "Skill India Digital / NSDC courses and ITI workshops", "Agri": "ICAR e-courses, NPTEL agriculture courses", "Hospitality": "NCHMCT resources, NSDC hospitality courses"}
SKILL_DSL = """
c|Programming|c programming,c language|60|
c++|Programming|cpp,cplusplus,c plus plus|70|c
c#|Programming|csharp,c sharp|60|
java|Programming|core java,java se|70|
python|Programming|python3,py,python programming|60|
javascript|Web|js,es6,ecmascript|60|html
typescript|Web|ts|30|javascript
go|Programming|golang|40|
rust|Programming|rustlang|60|
kotlin|Programming||40|java
swift|Programming|swiftlang|45|
dart|Programming||25|
php|Web||40|
ruby|Programming|ruby on rails,rails|40|
r|Data & AI|r programming,rstats|40|
scala|Programming||45|
matlab|Engineering|simulink|35|
bash scripting|Programming|shell scripting,bash,shell|20|
sql|Data & AI|mysql,postgresql,sqlite,t-sql,pl/sql,database queries|35|
html|Web|html5|15|
css|Web|css3,tailwind,bootstrap,sass|20|html
react|Web|reactjs,react.js,next.js|50|javascript,css
angular|Web|angularjs|45|typescript
vue|Web|vuejs,vue.js|35|javascript
node.js|Web|nodejs,express,express.js|40|javascript
django|Web||40|python
flask|Web|fastapi,rest api|30|python
spring boot|Web|spring|50|java
android development|Web|android,jetpack compose|60|kotlin
ios development|Web|ios,swiftui|60|swift
flutter|Web|flutter dart,cross platform apps|45|dart
react native|Web||45|react
wordpress|Web|cms|20|
git|Core CS|github,gitlab,version control|10|
data structures|Core CS|dsa,data structures and algorithms,algorithms|80|
operating systems|Core CS|os,operating system|40|
dbms|Core CS|database management systems,database design,normalization|35|sql
computer networks|Core CS|networking,tcp/ip,ccna,dns|40|
object oriented programming|Core CS|oop,oops|25|
system design|Core CS|low level design,hld|40|data structures
software testing|Core CS|manual testing,qa,test automation,selenium|30|
linux|Cloud & Security|ubuntu,unix|25|
docker|Cloud & Security|containers,containerization|25|linux
kubernetes|Cloud & Security|k8s|40|docker
aws|Cloud & Security|amazon web services,cloud computing,cloud|50|linux
azure|Cloud & Security|microsoft azure|45|
google cloud|Cloud & Security|gcp|45|
terraform|Cloud & Security|infrastructure as code,iac|25|aws
ci/cd|Cloud & Security|jenkins,github actions,devops|25|git
cybersecurity|Cloud & Security|ethical hacking,penetration testing,infosec,network security,cyber security|60|computer networks
cryptography|Cloud & Security||30|
excel|Data & AI|ms excel,spreadsheet,advanced excel,google sheets|25|
statistics|Data & AI|probability,statistical analysis|40|
data analysis|Data & AI|data analytics,data cleaning|40|excel
data visualization|Data & AI|matplotlib,seaborn,plotly,dashboards|25|
power bi|Data & AI|powerbi|30|excel
tableau|Data & AI||30|excel
machine learning|Data & AI|ml,scikit-learn,sklearn,predictive modeling|80|python,statistics
deep learning|Data & AI|neural networks,tensorflow,pytorch,keras|70|machine learning
nlp|Data & AI|natural language processing,text mining|45|machine learning
computer vision|Data & AI|opencv,image processing|45|deep learning
generative ai|Data & AI|llm,large language models,prompt engineering,chatgpt,rag,langchain|40|python
big data|Data & AI|spark,hadoop,kafka,data engineering,etl|60|sql
mongodb|Data & AI|nosql,redis|25|
blockchain|Data & AI|web3,smart contracts,solidity|45|
ar/vr|Design|augmented reality,virtual reality,unity,unreal engine,game development|50|
figma|Design|adobe xd,wireframing,prototyping,ui design|30|
ux research|Design|user research,usability testing,ux design|30|figma
graphic design|Design|photoshop,illustrator,canva,branding,typography|40|
video editing|Design|premiere pro,after effects,motion graphics,davinci resolve|40|
3d modeling|Design|blender,maya,animation|60|
autocad|Design|revit,solidworks,catia,cad,staad pro|40|
circuits|Electronics|electronics,analog electronics,digital electronics|50|
embedded systems|Electronics|embedded c,arduino,raspberry pi,microcontrollers,iot,stm32,rtos|60|c,circuits
vlsi|Electronics|verilog,vhdl,fpga,chip design|70|circuits
robotics|Electronics|ros,drones|60|embedded systems
plc and scada|Electronics|plc,automation,scada|40|
power systems|Engineering|electrical machines,power electronics,electrical engineering|60|
mechanics|Engineering|thermodynamics,strength of materials,machine design,fluid mechanics|60|
manufacturing|Engineering|cnc,welding,production,quality control|40|
structural engineering|Engineering|civil engineering,surveying,construction management,estimation|60|
renewable energy|Engineering|solar,solar pv,wind energy|30|
chemical engineering|Engineering|process engineering|60|
communication|Soft|verbal communication,written communication,interpersonal skills|20|
leadership|Soft|team management,team lead|20|communication
teamwork|Soft|collaboration|10|
problem solving|Soft|analytical thinking,logical reasoning,critical thinking|30|
time management|Soft|planning,productivity|10|
public speaking|Soft|presentation skills,presentations|20|communication
creativity|Soft|innovation,design thinking|15|
research|Soft|research methodology,literature review|25|
english|Languages|spoken english,business english,ielts,toefl|40|
hindi|Languages||40|
telugu|Languages||40|
tamil|Languages||40|
kannada|Languages||40|
malayalam|Languages||40|
french|Languages||60|
german|Languages|german language|60|
japanese|Languages|jlpt|80|
spanish|Languages||60|
project management|Business|pmp,stakeholder management|30|communication
agile|Business|scrum,kanban,jira|15|
business analysis|Business|requirements gathering,process mapping,business analyst|35|excel
product management|Business|product strategy,roadmapping|35|business analysis
entrepreneurship|Business|startup,business planning,business model|30|
sales|Business|business development,b2b sales,selling|25|communication
human resources|Business|hr,recruitment,payroll,talent acquisition|30|communication
operations management|Business|supply chain,logistics,procurement|35|
retail and e-commerce|Business|e-commerce,online selling,amazon seller|25|
event management|Business|events,wedding planning|20|
digital marketing|Business|social media marketing,seo,google ads,content marketing,email marketing,marketing|40|
content writing|Media|copywriting,blogging,technical writing|25|english
journalism|Media|news writing,reporting|30|
photography|Media|photo editing|30|
film making|Media|video production,filmmaking,screenwriting,direction|40|
music|Media|singing,music production|60|
acting|Media|theatre,voice-over,anchoring|40|
fashion design|Design|fashion,tailoring,styling|50|
interior design|Design|interiors,architecture design|50|
accounting|Finance|bookkeeping,financial accounting,tally,gst|50|
taxation|Finance|income tax,tax filing|35|accounting
auditing|Finance|audit,internal audit|35|accounting
financial modeling|Finance|valuation,financial analysis,corporate finance|45|excel,accounting
investment analysis|Finance|stock market,equity research,mutual funds,trading,wealth management|40|
banking operations|Finance|banking,credit analysis,loans|30|
insurance|Finance|risk management,actuarial science|30|
nursing care|Health|nursing,patient care|80|
pharmacology|Health|pharmacy,pharmacy practice,drug dispensing|70|
anatomy and physiology|Health|medical sciences,clinical basics,mbbs|120|
medical laboratory|Health|lab technician,pathology,microbiology,radiology|60|
physiotherapy|Health|rehabilitation|80|
nutrition|Health|dietetics,diet planning|40|
psychology|Health|counselling,mental health|50|
public health|Health|epidemiology,hospital administration,healthcare management|40|
biotechnology|Health|bioinformatics,genetics,lab techniques|60|
first aid|Health|bls,cpr|8|
teaching|Education|pedagogy,classroom management,lesson planning,tutoring|40|communication
curriculum design|Education|instructional design,edtech,special education|30|teaching
law|Law & Gov|legal research,constitutional law,corporate law,legal drafting,llb|120|english
indian polity|Law & Gov|governance,public administration,upsc,civil services,general studies|200|
quantitative aptitude|Law & Gov|aptitude,reasoning,competitive exams,ssc,banking exams,railways exam|120|
defence preparation|Law & Gov|nda,cds,afcat,army,police preparation|180|
agronomy|Agri|agriculture,crop science,horticulture,soil science,organic farming|50|
food technology|Agri|food processing,food safety,dairy,fisheries|40|
environmental science|Agri|forestry,climate,sustainability,water management|40|
hotel management|Hospitality|hospitality,front office,culinary arts,cooking,chef,housekeeping|60|
travel and tourism|Hospitality|tour guide,cabin crew,airline operations,aviation|40|
pilot training|Hospitality|dgca,commercial pilot,air traffic control|200|
electrician|Trades|wiring,house wiring|60|
plumbing|Trades|carpentry,masonry,painting|40|
automobile repair|Trades|mechanic,two-wheeler repair|60|
beauty and wellness|Trades|makeup,cosmetology,salon|50|
yoga and fitness|Trades|fitness training,sports coaching,yoga|50|
customer service|Soft|customer support,call center|15|communication
"""
SKILLS = {}
ALIAS = {}
for ln in SKILL_DSL.strip().splitlines():
    n, cat, al, h, pre = (ln.split("|") + [""])[:5]
    SKILLS[n] = dict(name=n, category=cat, aliases=[a for a in al.split(",") if a], hours=int(h), prereqs=[p for p in pre.split(",") if p],
                     resource=RES[cat], project=f"Build and publish a small {n} project and document what you learned")
    for a in [n] + SKILLS[n]["aliases"]:
        ALIAS[a] = n

CAREER_DSL = """
software-developer|Software Developer|Technology|c;java;python;data structures;git;problem solving;object oriented programming|coding;apps;puzzles|computer science;mathematics|4-9|Very High|Designs, writes and tests software for apps, websites and systems.|B.Tech/BCA/B.Sc CS + coding portfolio and DSA practice.|python
web-developer|Full-Stack Web Developer|Technology|html;css;javascript;react;node.js;sql;git|websites;design;coding|computer science|3.5-8|Very High|Builds complete websites and web apps, front end to back end.|BCA/B.Tech or self-learning + 3 deployed projects.|web-development
app-developer|Mobile App Developer|Technology|kotlin;android development;flutter;ios development;git;ux research|apps;gadgets;design|computer science|3.5-8|High|Creates Android and iOS apps used by millions.|Degree in CS/IT + Play Store / App Store projects.|web-development
game-developer|Game Developer|Technology|c++;c#;ar/vr;3d modeling;problem solving;creativity|games;animation;coding|computer science;mathematics|3-8|Moderate|Builds games and interactive experiences.|CS/Design degree + Unity or Unreal portfolio.|c-cpp-dsa
data-analyst|Data Analyst|Data & AI|sql;excel;python;data visualization;statistics;power bi;communication|data;numbers;patterns|mathematics;statistics;economics|3.5-7|Very High|Turns raw data into insights, reports and dashboards.|Any degree + SQL, Excel, BI tool + 3 dashboards.|data-analytics
data-scientist|Data Scientist|Data & AI|python;machine learning;statistics;sql;data visualization;deep learning|artificial intelligence;research;mathematics|mathematics;statistics;computer science|5-12|Very High|Builds models that predict and explain business outcomes.|B.Tech/B.Sc/MCA + ML projects on Kaggle.|machine-learning
ai-engineer|AI / Generative AI Engineer|Data & AI|python;generative ai;nlp;deep learning;machine learning;git|artificial intelligence;coding;research|computer science;mathematics|5-14|Very High|Builds applications with large language models and AI systems.|CS degree + LLM/RAG projects deployed online.|machine-learning
data-engineer|Data Engineer|Data & AI|sql;python;big data;aws;dbms;linux|data;cloud computing;automation|computer science|4-10|High|Builds the pipelines that move and store company data.|B.Tech/MCA + SQL, Spark, cloud basics.|sql-databases
devops-engineer|DevOps / Cloud Engineer|Technology|linux;docker;kubernetes;aws;ci/cd;terraform;git|cloud computing;automation;networks|computer science;information technology|4-10|Very High|Automates deployment and runs reliable cloud systems.|CS/IT degree + AWS/Azure certification.|cloud-devops
cyber-analyst|Cybersecurity Analyst|Technology|cybersecurity;computer networks;linux;cryptography;python;problem solving|cybersecurity;puzzles;networks|computer science;information technology|4-10|Very High|Protects systems and data from attacks.|B.Tech/BCA + CEH/Security+ and TryHackMe practice.|cybersecurity
network-engineer|Network Engineer|Technology|computer networks;linux;cybersecurity;problem solving;communication|networks;hardware;gadgets|computer science;electronics|3-7|High|Designs and maintains computer networks.|Diploma/B.Tech + CCNA certification.|networking
qa-engineer|QA / Test Automation Engineer|Technology|software testing;python;sql;git;problem solving;communication|coding;puzzles;apps|computer science|3-7|High|Ensures software works before users see it.|Any IT degree + Selenium and API testing.|software-testing
ui-ux-designer|UI/UX Designer|Design & Creative|figma;ux research;graphic design;html;css;communication|design;art;drawing;apps|fine arts;computer science|3.5-9|High|Designs easy and beautiful digital products.|Any degree + 4 case studies in a portfolio.|ui-ux-design
graphic-designer|Graphic Designer|Design & Creative|graphic design;creativity;video editing;communication|design;art;drawing;photography|fine arts|2.5-6|High|Creates visuals for brands, print and social media.|B.Des/BFA/any degree + portfolio.|ui-ux-design
animator|3D Artist / Animator|Design & Creative|3d modeling;video editing;creativity;graphic design|animation;film;art;games|fine arts|3-8|Moderate|Creates animation and visual effects for film, games and ads.|Animation diploma/degree + showreel.|ui-ux-design
embedded-engineer|Embedded / IoT Engineer|Engineering|embedded systems;c;circuits;python;robotics;problem solving|electronics;internet of things;robotics;gadgets|physics;electronics|3.5-8|High|Programs the chips inside smart devices and machines.|B.Tech ECE/EEE + Arduino/STM32 projects.|electrical-electronics
vlsi-engineer|VLSI / Chip Design Engineer|Engineering|vlsi;circuits;c;problem solving;embedded systems|electronics;hardware;puzzles|physics;electronics|5-12|High|Designs semiconductor chips.|B.Tech ECE + M.Tech VLSI (GATE) helpful.|electrical-electronics
electrical-engineer|Electrical Engineer|Engineering|power systems;circuits;plc and scada;renewable energy;electrician;problem solving|electronics;machines;building|physics;electrical engineering|3-7|High|Designs and maintains power and electrical systems.|B.Tech/Diploma EEE; PSU jobs via GATE.|electrical-electronics
mechanical-engineer|Mechanical Engineer|Engineering|mechanics;autocad;manufacturing;problem solving;matlab;project management|machines;vehicles;building|physics;mechanical engineering;mathematics|3-7|High|Designs and builds machines, engines and products.|B.Tech/Diploma Mechanical; GATE for PSUs.|mechanical-engineering
civil-engineer|Civil / Structural Engineer|Engineering|structural engineering;autocad;project management;mechanics;communication|construction;building;outdoors|mathematics;civil engineering;physics|3-7|High|Plans and builds roads, buildings and bridges.|B.Tech/Diploma Civil; govt jobs via APPSC/GATE.|civil-engineering
chemical-engineer|Chemical Engineer|Engineering|chemical engineering;mechanics;problem solving;excel;manufacturing|chemistry;experiments;machines|chemistry;mathematics|3.5-8|Moderate|Runs processes that make fuels, medicines and materials.|B.Tech Chemical Engineering.|mechanical-engineering
architect|Architect|Design & Creative|autocad;interior design;creativity;structural engineering;3d modeling|design;building;art;drawing|fine arts;mathematics|3-8|Moderate|Designs buildings and spaces.|B.Arch (NATA/JEE Paper 2) + COA registration.|civil-engineering
doctor|Doctor (MBBS)|Healthcare & Life Sciences|anatomy and physiology;pharmacology;communication;public health;first aid|healthcare;helping people;biology;medicine|biology;chemistry;physics|8-18|High|Diagnoses and treats patients.|NEET UG -> MBBS -> NMC registration.|healthcare
nurse|Nurse|Healthcare & Life Sciences|nursing care;first aid;communication;anatomy and physiology;teamwork|healthcare;helping people;elderly care|biology;health science|3-7|Very High|Provides patient care in hospitals and clinics.|B.Sc Nursing / GNM + INC registration.|healthcare
pharmacist|Pharmacist|Healthcare & Life Sciences|pharmacology;medical laboratory;communication;biotechnology|healthcare;chemistry;laboratory work|chemistry;biology|3-6|High|Dispenses medicines and advises on drug use.|D.Pharm/B.Pharm + PCI registration.|healthcare
physiotherapist|Physiotherapist|Healthcare & Life Sciences|physiotherapy;anatomy and physiology;communication;yoga and fitness|healthcare;fitness;helping people|biology;health science|3-7|High|Helps patients recover movement and strength.|BPT after Class 12 (BiPC).|healthcare
dietitian|Dietitian / Nutritionist|Healthcare & Life Sciences|nutrition;communication;anatomy and physiology;psychology|healthcare;fitness;cooking|biology;home science|2.5-6|High|Plans diets for health and wellness.|B.Sc Nutrition/Dietetics.|healthcare
psychologist|Psychologist / Counsellor|Healthcare & Life Sciences|psychology;communication;research;teamwork|psychology;counselling;helping people|psychology;sociology|3-7|High|Supports mental health and guidance.|BA/B.Sc Psychology + MA/M.Sc + RCI licence for clinical.|healthcare
biotech-scientist|Biotechnologist / Researcher|Education & Research|biotechnology;research;statistics;medical laboratory;english|research;laboratory work;genetics;biology|biology;chemistry|3-8|Moderate|Researches life sciences for medicine, farming and industry.|B.Sc/B.Tech Biotech + M.Sc + CSIR NET/GATE.|healthcare
chartered-accountant|Chartered Accountant|Finance & Banking|accounting;taxation;auditing;excel;communication|accounting;numbers;finance|accountancy;commerce;economics|7-13|High|Audits accounts, files taxes and advises on finance.|CA Foundation -> Inter -> Final via ICAI.|finance-accounting
financial-analyst|Financial Analyst|Finance & Banking|financial modeling;excel;investment analysis;accounting;communication|finance;investing;numbers;economics|commerce;economics;accountancy|4-9|High|Analyses companies and markets for investment decisions.|B.Com/BBA + MBA Finance/CFA.|finance-accounting
bank-officer|Bank PO / Clerk|Finance & Banking|banking operations;quantitative aptitude;communication;english;customer service|banking;public service;numbers|economics;commerce|4-9|Very High|Serves customers and manages banking operations.|Any degree + IBPS / SBI PO / Clerk exams.|banking-govt
business-analyst|Business Analyst|Business & Management|business analysis;excel;sql;communication;agile;power bi|business;strategy;numbers|business studies;economics|4-9|High|Connects business needs to technical solutions.|Any degree + BA certification / MBA.|business-product
product-manager|Product Manager|Business & Management|product management;business analysis;agile;communication;leadership;data analysis|strategy;apps;management|business studies;computer science|8-18|High|Decides what products to build and why.|Experience + MBA or product courses.|business-product
digital-marketer|Digital Marketing Specialist|Business & Management|digital marketing;content writing;graphic design;data analysis;communication|marketing;social media;writing;e-commerce|business studies;english|3-7|Very High|Grows brands online through search, social and ads.|Any degree + Google/Meta certifications.|digital-marketing
hr-executive|HR Executive|Business & Management|human resources;communication;teamwork;leadership;english|helping people;management;community|psychology;business studies|3-6|High|Hires, trains and supports employees.|BBA/MBA HR or any degree.|hr
entrepreneur|Entrepreneur|Business & Management|entrepreneurship;sales;leadership;digital marketing;financial modeling;communication|entrepreneurship;business;strategy|business studies;economics|0-0|Moderate|Starts and grows a business.|Idea + skills; incubators like T-Hub and Startup India.|business-product
civil-servant|IAS / IPS / Civil Servant|Law & Public Service|indian polity;quantitative aptitude;english;communication;leadership;research|public service;politics;history;community|political science;history;geography|8-14|High|Runs government administration and policy.|Any degree -> UPSC Civil Services Exam.|banking-govt
govt-job|SSC / Railways / State Govt Officer|Law & Public Service|quantitative aptitude;indian polity;english;communication;time management|public service;community|general knowledge;mathematics|3.5-8|Very High|Central and state government jobs.|Degree/Intermediate + SSC, RRB, APPSC/TSPSC exams.|banking-govt
lawyer|Lawyer / Advocate|Law & Public Service|law;english;research;public speaking;communication;problem solving|law;justice;politics;history|law studies;political science;english|3-8|High|Represents clients and gives legal advice.|CLAT / LAWCET -> LLB -> Bar Council enrolment.|banking-govt
defence-officer|Defence Officer / Agniveer|Defence & Security|defence preparation;yoga and fitness;leadership;teamwork;quantitative aptitude|defence;adventure;sports;public service|physical education;general knowledge|6-12|High|Serves in the army, navy, air force or police.|NDA/CDS/AFCAT/Agniveer + police recruitment.|banking-govt
teacher|School Teacher|Education & Research|teaching;communication;curriculum design;public speaking;psychology|teaching;children;helping people|english;hindi|3-7|Very High|Teaches and mentors school students.|Degree + B.Ed + TET/CTET.|teaching
professor|College Lecturer / Professor|Education & Research|teaching;research;english;public speaking;communication|teaching;research;community|english;mathematics|5-10|High|Teaches and researches at colleges.|Master's + UGC NET / PhD.|teaching
journalist|Journalist / Content Creator|Media & Communication|journalism;content writing;english;communication;photography;research|journalism;writing;storytelling;social media|journalism and mass communication;english|3-7|High|Reports news and creates stories across media.|BA JMC / any degree + portfolio.|digital-marketing
filmmaker|Filmmaker / Video Producer|Media & Communication|film making;video editing;photography;creativity;communication|film;videography;storytelling;acting|fine arts;english|2.5-8|Moderate|Creates films, ads and online videos.|FTII/SRFTI or mass comm + showreel.|digital-marketing
fashion-designer|Fashion Designer|Design & Creative|fashion design;graphic design;creativity;communication|fashion;design;art;crafts|fine arts|3-8|Moderate|Designs clothing and accessories.|NIFT / B.Des Fashion.|ui-ux-design
interior-designer|Interior Designer|Design & Creative|interior design;autocad;creativity;3d modeling;communication|interiors;design;building;crafts|fine arts|3-7|High|Designs beautiful, functional indoor spaces.|B.Des Interior / diploma + portfolio.|ui-ux-design
agri-officer|Agriculture / Horticulture Officer|Agriculture & Environment|agronomy;food technology;environmental science;research;communication|agriculture;nature;environment;animals|agriculture;biology|3-7|High|Advises farmers and improves crop output.|B.Sc Agriculture (EAPCET / ICAR AIEEA).|banking-govt
food-technologist|Food Technologist|Agriculture & Environment|food technology;biotechnology;manufacturing;research;nutrition|cooking;laboratory work;agriculture|chemistry;biology|3-7|Moderate|Develops and checks safe, quality food products.|B.Tech/B.Sc Food Technology.|mechanical-engineering
environmentalist|Environmental Scientist|Agriculture & Environment|environmental science;research;statistics;renewable energy;communication|environment;nature;outdoors;research|environmental science;geography|3-7|Moderate|Protects ecosystems and manages sustainability.|B.Sc/B.Tech Environmental Science.|healthcare
hotel-manager|Hotel / Hospitality Manager|Hospitality & Aviation|hotel management;customer service;communication;leadership;event management|hospitality;cooking;travel;events|home science;english|3-7|High|Manages hotels, restaurants and guest experience.|BHM via NCHM JEE.|hr
chef|Chef|Hospitality & Aviation|hotel management;nutrition;creativity;teamwork;time management|cooking;hospitality;crafts|home science|2.5-6|High|Creates menus and runs kitchens.|BHM / culinary diploma.|hr
cabin-crew|Cabin Crew / Airline Staff|Hospitality & Aviation|travel and tourism;customer service;communication;english;first aid|travel;aviation;hospitality|english|3-7|High|Looks after passenger safety and comfort.|Class 12 + airline selection process.|hr
pilot|Commercial Pilot|Hospitality & Aviation|pilot training;english;problem solving;leadership;first aid|aviation;adventure;space|physics;mathematics|12-25|Niche|Flies passenger and cargo aircraft.|Class 12 PCM + DGCA CPL training.|hr
fitness-coach|Fitness Trainer / Sports Coach|Sports & Fitness|yoga and fitness;nutrition;communication;first aid;leadership|fitness;sports;helping people|physical education;biology|2-6|High|Trains people for fitness and sport.|B.P.Ed / certification courses.|hr
electrician-trade|Electrician / ITI Technician|Skilled Trades|electrician;circuits;plumbing;customer service;first aid|repair work;machines;building|vocational studies;physics|2-4.5|Very High|Installs and repairs electrical systems.|ITI (NCVT) after Class 10.|electrical-electronics
auto-mechanic|Automobile Technician|Skilled Trades|automobile repair;mechanics;electrician;customer service|vehicles;repair work;machines|vocational studies|2-5|High|Services and repairs vehicles, including EVs.|ITI / diploma automobile.|mechanical-engineering
beautician|Beautician / Makeup Artist|Skilled Trades|beauty and wellness;customer service;creativity;communication|beauty;fashion;art|home science|1.8-5|High|Provides beauty and styling services.|Cosmetology courses (NSDC).|hr
social-worker|Social Worker / NGO Manager|Law & Public Service|public health;communication;leadership;research;teamwork|social work;community;helping people;children|sociology;psychology|2.5-6|Moderate|Works for social change in communities.|BA/MSW + NGO experience.|hr
"""
CAREERS = []
for ln in CAREER_DSL.strip().splitlines():
    i, t, d, sk, it, su, sal, dem, ab, path, tr = ln.split("|")
    lo, hi = [float(x) for x in sal.split("-")]
    CAREERS.append(dict(id=i, title=t, domain=d, skills=[s for s in sk.split(";") if s], interests=[x for x in it.split(";") if x],
                        subjects=[x for x in su.split(";") if x], salary=(lo, hi), demand=dem, about=ab, path=path, track=tr))
CAREER_BY_ID = {c["id"]: c for c in CAREERS}
