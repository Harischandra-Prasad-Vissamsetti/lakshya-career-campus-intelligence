"""Admission Desk knowledge (compact). Always verify on the official notification."""
LEVELS = [("class10","Class 10 / SSC / Matriculation"),("class12","Class 12 / Intermediate / +2"),("diploma","Diploma / Polytechnic / ITI"),("ug","Bachelor's degree"),("pg","Master's degree")]
STREAMS = {"class10":[],"class12":["MPC","BiPC","MEC/CEC (Commerce)","HEC (Arts)","Vocational"],"diploma":["Engineering diploma","ITI trade","D.Pharm"],
 "ug":["B.Tech/B.E.","B.Sc","B.Com","BA","BCA","BBA","B.Pharm","Other degree"],"pg":["M.Tech","M.Sc","MCA","MBA","MA/M.Com","Other master's"]}
# id|from|streams(any or ;list)|min%|title|exams(;)|summary|field
PATHWAYS = """
inter-mpc|class10|any|50|Intermediate / Class 11-12 - MPC (Maths, Physics, Chemistry)|state-merit|Base for engineering, architecture, defence and science. Admission by Class 10 marks in state junior colleges or CBSE/ICSE Class 11.|science
inter-bipc|class10|any|50|Intermediate / Class 11-12 - BiPC (Biology)|state-merit|Base for medicine (NEET), pharmacy, nursing, agriculture and life sciences.|medical
inter-commerce|class10|any|40|Intermediate / Class 11-12 - MEC / CEC (Commerce)|state-merit|Base for B.Com, BBA, CA, CS, CMA and banking careers.|commerce
inter-arts|class10|any|35|Intermediate / Class 11-12 - HEC (Arts and Humanities)|state-merit|Base for BA, law, journalism, civil services and teaching.|arts
polytechnic|class10|any|40|Polytechnic Diploma in Engineering (3 years)|polycet|Entry via POLYCET (AP/Telangana) or state entrance; direct job skills and lateral entry to B.Tech 2nd year.|polytechnic
iti|class10|any|35|ITI trades (1-2 years, NCVT)|iti-merit|Electrician, fitter, welder, COPA, mechanic and more; merit-based admission, apprenticeship and govt jobs.|vocational
agniveer10|class10|any|45|Agniveer (Army GD / Tradesman) after Class 10|defence-rally|Recruitment via online exam, physical and medical tests. Age and education limits apply.|defence
btech-jee|class12|MPC|75|B.Tech at IITs, NITs, IIITs (central route)|jee-main;jee-advanced|JEE Main for NITs/IIITs/GFTIs, JEE Advanced for IITs, seats via JoSAA counselling. About 75% in Class 12 (65% SC/ST) or top-20 percentile.|engineering
btech-state|class12|MPC|45|B.Tech in state universities and colleges (AP/TS EAPCET)|eapcet|AP EAPCET / TS EAPCET rank, web counselling by the state council; fee reimbursement for eligible categories.|engineering
btech-private|class12|MPC|60|B.Tech at private / deemed universities|viteee;bitsat;jee-main|Own tests (BITSAT, VITEEE, SRMJEEE etc.) or JEE Main score; check AICTE approval and NAAC grade.|engineering
barch|class12|MPC|50|B.Arch (Architecture)|nata;jee-main|NATA or JEE Main Paper 2, then counselling; Council of Architecture registration.|design-arch
mbbs|class12|BiPC|50|MBBS / BDS / BAMS / BHMS (medicine)|neet-ug|NEET UG rank, MCC counselling (central/all-India quota) and state counselling. Minimum about 50% in PCB (40% SC/ST/OBC).|medical
bpharm|class12|BiPC;MPC|45|B.Pharm / Pharm.D|eapcet|AP/TS EAPCET (BiPC stream) or state entrance; PCI/AICTE approved colleges.|pharmacy
nursing-allied|class12|BiPC|45|B.Sc Nursing, BPT, MLT, Allied Health|neet-ug;state-merit|Merit / state entrance; Nursing needs INC-approved college.|nursing-allied
bsc-agri|class12|BiPC;MPC|50|B.Sc Agriculture / Horticulture / Forestry / Fisheries|eapcet;icar-aieea|AP/TS EAPCET (agriculture) or ICAR AIEEA UG via NTA CUET.|agriculture
bsc|class12|any|45|B.Sc (Physics, Maths, Chemistry, Computers, Data Science, Biotech)|cuet-ug;state-merit|CUET UG for central universities; most state colleges admit on Class 12 merit.|science
bca|class12|any|45|BCA (Computer Applications)|cuet-ug;state-merit|Open to all streams in most universities (some need Maths); strong route to IT jobs and MCA.|computer-applications
bcom|class12|any|45|B.Com (General / Computers / Honours)|cuet-ug;state-merit|Merit or CUET UG; gateway to CA, CS, CMA, banking and finance.|commerce
bba|class12|any|50|BBA / BMS / BBM (Management)|cuet-ug;ipmat;state-merit|CUET UG, IPMAT (IIM Indore/Rohtak) or college tests, then MBA.|management
ba|class12|any|40|BA (English, Economics, History, Psychology, Public Admin, Journalism)|cuet-ug;state-merit|CUET UG for central universities; merit elsewhere. Good base for UPSC and teaching.|arts-humanities
law5|class12|any|45|5-year integrated LLB (BA/BBA/B.Com LLB)|clat;ailet;lawcet|CLAT for NLUs, AILET for NLU Delhi, AP/TS LAWCET for state universities; Bar Council approval.|law
bhm|class12|any|50|BHM - Hotel Management|nchm-jee|NCHM JEE for IHMs; many private colleges admit by merit.|hotel-management
bdes|class12|any|50|B.Des / Fashion / Design|uceed;nift;nid-dat|UCEED (IITs), NID DAT, NIFT entrance; portfolio and studio test.|design-arch
nda|class12|MPC|50|NDA (Army/Navy/Air Force)|nda|UPSC NDA exam + SSB interview; unmarried male/female candidates within age limits.|defence
ca-found|class12|any|0|CA / CS / CMA Foundation|icai-found|Register with ICAI/ICSI/ICMAI after Class 12 (or Class 10 for some registrations), then Intermediate and Final.|commerce
bed-itep|class12|any|50|Integrated B.Ed (ITEP) / B.P.Ed|ncet|NCET entry to 4-year integrated teacher education.|education
aviation|class12|MPC|50|Commercial pilot / aviation courses|dgca-cpl|Class 12 with Physics and Maths, DGCA medical, flying school; high cost.|aviation-maritime
open12|class12|any|0|Open and distance degrees (IGNOU, Dr BR Ambedkar Open University)|open-merit|Valid UGC-DEB recognised degrees; study while working.|open-distance
lateral|diploma|Engineering diploma|50|Lateral entry B.Tech (2nd year)|ecet;leet|ECET (AP/TS) or LEET for direct entry to second year after polytechnic diploma.|engineering
dpharm-bpharm|diploma|D.Pharm|50|B.Pharm lateral entry|ecet|Lateral entry to B.Pharm second year via state ECET.|pharmacy
diploma-jobs|diploma|any|0|Jobs and apprenticeships after diploma/ITI|apprentice|Apprenticeship (NAPS), PSU/railway technician posts, private jobs, plus bridge courses.|vocational
mtech|ug|B.Tech/B.E.|60|M.Tech / M.E.|gate;pgecet|GATE score for IITs/NITs/PSUs, PGECET for AP/TS state colleges.|engineering
mca|ug|any|50|MCA (Master of Computer Applications)|nimcet;icet|NIMCET (NITs) or AP/TS ICET; BCA/B.Sc with Maths at 10+2 or degree level.|computer-applications
mba|ug|any|50|MBA / PGDM|cat;xat;mat;cmat;icet|CAT/XAT/CMAT/MAT or AP/TS ICET plus GD-PI; any degree with about 50%.|management
msc|ug|B.Sc|50|M.Sc (Science)|cuet-pg;iit-jam|CUET PG, IIT JAM (IITs/IISc) or university tests.|science
ma-mcom|ug|BA;B.Com|45|MA / M.Com|cuet-pg;state-merit|CUET PG for central universities, merit or entrance in state universities.|arts-humanities
llb3|ug|any|45|3-year LLB|lawcet;clat|Any degree with about 45%; AP/TS LAWCET; Bar Council approval.|law
bed|ug|any|50|B.Ed (Teacher training)|edcet|AP/TS EdCET; required for school teaching along with TET/CTET.|education
mpharm|ug|B.Pharm|55|M.Pharm|gpat|GPAT score; AICTE scholarship for GPAT qualified.|pharmacy
mdms|ug|Other degree|50|MD / MS (after MBBS)|neet-pg|NEET PG ranks; counselling by MCC and states.|medical
upsc|ug|any|0|UPSC Civil Services (IAS/IPS/IFS)|upsc-cse|Any degree; prelims, mains, interview; age limits and attempts apply.|civil-services
govt-jobs|ug|any|0|SSC CGL, Banking (IBPS/SBI), Railways, APPSC/TSPSC|ssc-bank|Any degree; competitive exams; strong govt job route.|banking-finance
defence-ug|ug|any|50|Defence officer entry (CDS, AFCAT)|cds;afcat|Graduates can join as officers via CDS (UPSC) or AFCAT, then SSB interview.|defence
phd|pg|any|55|PhD / Research (JRF)|ugc-net;csir-net;gate|UGC NET / CSIR NET JRF or GATE for funded research; university entrance tests.|research
lecturer|pg|any|55|Assistant Professor / Lecturer|ugc-net;set|UGC NET or state SET (or PhD) for college teaching.|education
job-skill|pg|any|0|Job-ready certifications after Master's|certifications|Industry certifications (cloud, data, finance) plus campus placements.|vocational
"""
EXAMS = {"state-merit":"Merit of previous qualifying exam (no entrance test)","jee-main":"JEE Main (NTA) - engineering, NITs/IIITs","jee-advanced":"JEE Advanced (IIT-conducted) - IITs",
 "eapcet":"AP EAPCET / TS EAPCET - state engineering, agriculture, pharmacy","polycet":"POLYCET (AP/Telangana) - polytechnic diploma","neet-ug":"NEET UG (NTA) - medical/dental/AYUSH/nursing",
 "nata":"NATA (Council of Architecture) - architecture","cuet-ug":"CUET UG (NTA) - central and many state/private universities","cuet-pg":"CUET PG (NTA) - master's in central universities",
 "clat":"CLAT (Consortium of NLUs) - law","ailet":"AILET (NLU Delhi) - law","lawcet":"AP LAWCET / TS LAWCET - state law courses","nchm-jee":"NCHM JEE (NTA) - hotel management",
 "uceed":"UCEED (IIT Bombay) - design","nift":"NIFT entrance - fashion and design","nid-dat":"NID DAT - design","nda":"NDA/NA exam (UPSC) - defence academy","ipmat":"IPMAT - integrated management at IIM Indore/Rohtak",
 "icai-found":"CA/CS/CMA Foundation registration and exam","ncet":"NCET - integrated teacher education (ITEP)","dgca-cpl":"DGCA medical and flying school selection","ecet":"AP/TS ECET - lateral entry",
 "leet":"LEET - lateral entry in some states","gate":"GATE - M.Tech, PSU jobs, research","pgecet":"AP/TS PGECET - state M.Tech/M.Pharm","nimcet":"NIMCET - MCA at NITs","icet":"AP ICET / TS ICET - MBA/MCA",
 "cat":"CAT (IIMs) - MBA","xat":"XAT - XLRI and others","mat":"MAT - MBA","cmat":"CMAT (NTA) - MBA","iit-jam":"IIT JAM - M.Sc at IITs/IISc","gpat":"GPAT (NTA) - M.Pharm","edcet":"AP/TS EdCET - B.Ed",
 "neet-pg":"NEET PG (NBEMS) - MD/MS","upsc-cse":"UPSC Civil Services Exam","ssc-bank":"SSC CGL / IBPS / SBI / RRB exams","cds":"CDS (UPSC)","afcat":"AFCAT (Indian Air Force)","ugc-net":"UGC NET (NTA)",
 "csir-net":"CSIR UGC NET (NTA)","set":"State Eligibility Test","viteee":"VITEEE (VIT)","bitsat":"BITSAT (BITS Pilani)","icar-aieea":"ICAR AIEEA UG (via NTA)","iti-merit":"ITI merit/counselling (NCVT/SCVT)",
 "defence-rally":"Agniveer online CEE + physical tests","open-merit":"Open admission (UGC-DEB recognised)","apprentice":"NAPS apprenticeship / direct job","certifications":"Industry certification exams"}
# name|short|type|category|state|city|levels|fields|admission
INSTITUTIONS = """
Indian Institute of Technology Madras|IIT Madras|IIT|central|Tamil Nadu|Chennai|ug;pg;phd|engineering;science;management|B.Tech via JEE Advanced (JoSAA); M.Tech via GATE; M.Sc via IIT JAM
Indian Institute of Technology Bombay|IIT Bombay|IIT|central|Maharashtra|Mumbai|ug;pg;phd|engineering;science;design-arch|B.Tech via JEE Advanced (JoSAA); B.Des via UCEED; M.Tech via GATE
Indian Institute of Technology Delhi|IIT Delhi|IIT|central|Delhi|New Delhi|ug;pg;phd|engineering;science|B.Tech via JEE Advanced; M.Tech via GATE
Indian Institute of Technology Hyderabad|IIT Hyderabad|IIT|central|Telangana|Sangareddy|ug;pg;phd|engineering;science|B.Tech via JEE Advanced; M.Tech via GATE
Indian Institute of Technology Tirupati|IIT Tirupati|IIT|central|Andhra Pradesh|Tirupati|ug;pg;phd|engineering;science|B.Tech via JEE Advanced; M.Tech via GATE
Indian Institute of Technology Kharagpur|IIT Kharagpur|IIT|central|West Bengal|Kharagpur|ug;pg;phd|engineering;science;law;management|B.Tech via JEE Advanced; M.Tech via GATE
Indian Institute of Technology Kanpur|IIT Kanpur|IIT|central|Uttar Pradesh|Kanpur|ug;pg;phd|engineering;science|B.Tech via JEE Advanced; M.Tech via GATE
Indian Institute of Science|IISc|Institute of National Importance|central|Karnataka|Bengaluru|ug;pg;phd|science;engineering;research|B.S. Research via JEE/KVPY-successor routes and CUET; M.Tech via GATE; PhD via own tests
National Institute of Technology Warangal|NIT Warangal|NIT|central|Telangana|Warangal|ug;pg;phd|engineering;science;management|B.Tech via JEE Main (JoSAA); M.Tech via GATE; MCA via NIMCET
National Institute of Technology Andhra Pradesh|NIT AP|NIT|central|Andhra Pradesh|Tadepalligudem|ug;pg;phd|engineering|B.Tech via JEE Main (JoSAA)
National Institute of Technology Tiruchirappalli|NIT Trichy|NIT|central|Tamil Nadu|Tiruchirappalli|ug;pg;phd|engineering;computer-applications;management|B.Tech via JEE Main; MCA via NIMCET
National Institute of Technology Karnataka|NITK Surathkal|NIT|central|Karnataka|Surathkal|ug;pg;phd|engineering|B.Tech via JEE Main; M.Tech via GATE
International Institute of Information Technology Hyderabad|IIIT Hyderabad|IIIT|autonomous|Telangana|Hyderabad|ug;pg;phd|engineering;science;computer-applications|UG via JEE Main / UGEE; PG via PGEE
Rajiv Gandhi University of Knowledge Technologies|RGUKT|IIIT|state|Andhra Pradesh|Nuzvid, Ongole, RK Valley, Srikakulam|ug|engineering|6-year integrated B.Tech after Class 10, merit by SSC marks (AP)
Indian Institute of Management Visakhapatnam|IIM Visakhapatnam|IIM|central|Andhra Pradesh|Visakhapatnam|pg;phd|management|MBA via CAT, then WAT/PI
Indian Institute of Management Ahmedabad|IIM Ahmedabad|IIM|central|Gujarat|Ahmedabad|pg;phd|management|MBA/PGP via CAT, then WAT/PI
Indian School of Business|ISB|Private University|private|Telangana|Hyderabad|pg|management|PGP via GMAT/GRE and essays
National Law School of India University|NLSIU|NLU|central|Karnataka|Bengaluru|ug;pg;phd|law|BA LLB via CLAT; LLM via CLAT PG
NALSAR University of Law|NALSAR|NLU|state|Telangana|Hyderabad|ug;pg;phd|law|BA LLB via CLAT; LLM via CLAT PG
Damodaram Sanjivayya National Law University|DSNLU|NLU|state|Andhra Pradesh|Visakhapatnam|ug;pg|law|BA LLB via CLAT
University of Hyderabad|UoH|Central University|central|Telangana|Hyderabad|ug;pg;phd|science;arts-humanities;management|Integrated and PG via CUET PG / university test
English and Foreign Languages University|EFLU|Central University|central|Telangana|Hyderabad|ug;pg;phd|arts-humanities|UG/PG via CUET and university test
Maulana Azad National Urdu University|MANUU|Central University|central|Telangana|Hyderabad|ug;pg;phd;diploma|arts-humanities;education;engineering|CUET / own entrance, distance and polytechnic available
Central University of Andhra Pradesh|CUAP|Central University|central|Andhra Pradesh|Anantapur|ug;pg;phd|science;arts-humanities;management|CUET UG / CUET PG
Delhi University|DU|Central University|central|Delhi|New Delhi|ug;pg;phd|arts-humanities;science;commerce;law|UG via CUET UG with CSAS portal; PG via CUET PG
Jawaharlal Nehru University|JNU|Central University|central|Delhi|New Delhi|pg;phd|arts-humanities;science|PG via CUET PG, PhD via NET/JRF plus entrance
Banaras Hindu University|BHU|Central University|central|Uttar Pradesh|Varanasi|ug;pg;phd|arts-humanities;science;medical;engineering|UG/PG via CUET; medicine via NEET
Aligarh Muslim University|AMU|Central University|central|Uttar Pradesh|Aligarh|ug;pg;phd|arts-humanities;science;engineering;law|University entrance tests
Jamia Millia Islamia|JMI|Central University|central|Delhi|New Delhi|ug;pg;phd|engineering;arts-humanities;design-arch|University entrance and CUET
Pondicherry University|PU|Central University|central|Puducherry|Puducherry|ug;pg;phd|science;arts-humanities;management|CUET UG/PG
Indira Gandhi National Open University|IGNOU|Open University|central|Delhi|New Delhi|ug;pg;diploma|open-distance|Open admission, UGC-DEB recognised degrees
All India Institute of Medical Sciences, Mangalagiri|AIIMS Mangalagiri|Medical College|central|Andhra Pradesh|Mangalagiri|ug;pg|medical;nursing-allied|MBBS via NEET UG (MCC counselling)
All India Institute of Medical Sciences, Delhi|AIIMS Delhi|Medical College|central|Delhi|New Delhi|ug;pg;phd|medical;nursing-allied|MBBS via NEET UG (MCC); MD/MS via NEET PG
Osmania Medical College|OMC|Medical College|state|Telangana|Hyderabad|ug;pg|medical|MBBS via NEET UG with state counselling (KNRUHS)
Andhra Medical College|AMC Visakhapatnam|Medical College|state|Andhra Pradesh|Visakhapatnam|ug;pg|medical|MBBS via NEET UG with state counselling (NTRUHS)
Andhra University|AU|State University|state|Andhra Pradesh|Visakhapatnam|ug;pg;phd|engineering;science;arts-humanities;law;management|PG via AP CETs; UG via affiliated colleges (merit/EAPCET)
Sri Venkateswara University|SVU|State University|state|Andhra Pradesh|Tirupati|ug;pg;phd|science;arts-humanities;engineering|AP PGCET / university tests; UG via affiliated colleges
Acharya Nagarjuna University|ANU|State University|state|Andhra Pradesh|Guntur|ug;pg;phd|science;arts-humanities;law;education|AP CET / merit
Jawaharlal Nehru Technological University Kakinada|JNTUK|Technical University (state)|state|Andhra Pradesh|Kakinada|ug;pg;phd|engineering;pharmacy;management|B.Tech via AP EAPCET counselling in affiliated colleges; M.Tech via PGECET/GATE
Jawaharlal Nehru Technological University Anantapur|JNTUA|Technical University (state)|state|Andhra Pradesh|Ananthapuramu|ug;pg;phd|engineering;pharmacy|B.Tech via AP EAPCET; M.Tech via PGECET
Acharya N.G. Ranga Agricultural University|ANGRAU|Agricultural University|state|Andhra Pradesh|Guntur|ug;pg;phd|agriculture|B.Sc Agriculture via AP EAPCET (agriculture)
Osmania University|OU|State University|state|Telangana|Hyderabad|ug;pg;phd|engineering;science;arts-humanities;law;commerce|PG via CPGET; UG via TS DOST for affiliated colleges
Jawaharlal Nehru Technological University Hyderabad|JNTUH|Technical University (state)|state|Telangana|Hyderabad|ug;pg;phd|engineering;pharmacy|B.Tech via TS EAPCET counselling; M.Tech via TS PGECET/GATE
Kakatiya University|KU|State University|state|Telangana|Warangal|ug;pg;phd|science;arts-humanities;law;commerce|CPGET / TS DOST
Professor Jayashankar Telangana State Agricultural University|PJTSAU|Agricultural University|state|Telangana|Hyderabad|ug;pg;phd|agriculture|B.Sc Agriculture via TS EAPCET (agriculture)
Dr. B.R. Ambedkar Open University|BRAOU|Open University|state|Telangana|Hyderabad|ug;pg;diploma|open-distance|Open admission, UGC-DEB recognised
Government Polytechnic Colleges - Andhra Pradesh|AP Polytechnics|Polytechnic system|system|Andhra Pradesh|Across the state|diploma|polytechnic|After Class 10 via AP POLYCET and SBTET AP counselling
Government Polytechnic Colleges - Telangana|TS Polytechnics|Polytechnic system|system|Telangana|Across the state|diploma|polytechnic|After Class 10 via TS POLYCET and SBTET TS counselling
Industrial Training Institutes (NCVT/SCVT)|ITIs|ITI system|system|All states|Across India|diploma|vocational|After Class 8/10 via state ITI merit counselling
Intermediate Board Junior Colleges (AP/Telangana)|Junior Colleges|Other|system|Andhra Pradesh|Across AP and Telangana|ug|science;commerce;arts-humanities|After SSC by merit or state admission portal
Anna University|AU Chennai|State University|state|Tamil Nadu|Chennai|ug;pg;phd|engineering;management;computer-applications|B.E./B.Tech via TNEA counselling
University of Mumbai|MU|State University|state|Maharashtra|Mumbai|ug;pg;phd|arts-humanities;commerce;science;law|Merit via affiliated college admission portal
Savitribai Phule Pune University|SPPU|State University|state|Maharashtra|Pune|ug;pg;phd|science;engineering;arts-humanities;management|Affiliated colleges; MHT-CET for engineering
Visvesvaraya Technological University|VTU|Technical University (state)|state|Karnataka|Belagavi|ug;pg;phd|engineering;management|B.E. via KCET/COMEDK; PG via PGCET
Bangalore University|BU|State University|state|Karnataka|Bengaluru|ug;pg;phd|science;arts-humanities;law;commerce|Merit / KSET
University of Calcutta|CU|State University|state|West Bengal|Kolkata|ug;pg;phd|arts-humanities;science;commerce;law|Merit; engineering via WBJEE
Jadavpur University|JU|State University|state|West Bengal|Kolkata|ug;pg;phd|engineering;arts-humanities;science|Engineering via WBJEE; arts via university test
University of Kerala|UoK|State University|state|Kerala|Thiruvananthapuram|ug;pg;phd|science;arts-humanities;commerce|Merit via CAP; engineering via KEAM
Gujarat University|GU|State University|state|Gujarat|Ahmedabad|ug;pg;phd|science;arts-humanities;commerce;law|Merit via ACPC / university portal
Panjab University|PU Chandigarh|State University|state|Chandigarh|Chandigarh|ug;pg;phd|science;arts-humanities;law;engineering|PU-CET and CUET
University of Delhi - Delhi Technological University|DTU|State University|state|Delhi|New Delhi|ug;pg;phd|engineering;management|B.Tech via JEE Main (JAC Delhi)
Savitribai - SRM Institute of Science and Technology|SRM IST|Deemed University|deemed|Tamil Nadu|Chennai|ug;pg;phd|engineering;medical;management;law|SRMJEEE / own tests, merit scholarships
Vellore Institute of Technology|VIT|Deemed University|deemed|Tamil Nadu|Vellore|ug;pg;phd|engineering;management;science|VITEEE entrance (VIT-AP campus in Andhra Pradesh)
Birla Institute of Technology and Science Pilani|BITS Pilani|Deemed University|deemed|Rajasthan|Pilani|ug;pg;phd|engineering;science;management|B.E. via BITSAT (campuses Pilani, Goa, Hyderabad, Dubai)
Manipal Academy of Higher Education|MAHE|Deemed University|deemed|Karnataka|Manipal|ug;pg;phd|engineering;medical;management;pharmacy|MET / NEET / own entrance
Amrita Vishwa Vidyapeetham|Amrita|Deemed University|deemed|Tamil Nadu|Coimbatore|ug;pg;phd|engineering;medical;management|AEEE / NEET / own tests
KL University|KLU|Deemed University|deemed|Andhra Pradesh|Vaddeswaram, Guntur|ug;pg;phd|engineering;management;pharmacy;law|KLEEE / JEE Main score
SRM University AP|SRM-AP|Private University|private|Andhra Pradesh|Amaravati|ug;pg;phd|engineering;science;management|SRMJEEE / JEE Main / merit
VIT-AP University|VIT-AP|Private University|private|Andhra Pradesh|Amaravati|ug;pg;phd|engineering;management|VITEEE
GITAM University|GITAM|Deemed University|deemed|Andhra Pradesh|Visakhapatnam|ug;pg;phd|engineering;management;law;pharmacy|GAT entrance
Mahindra University|MU Hyderabad|Private University|private|Telangana|Hyderabad|ug;pg;phd|engineering;management;law|Own tests / JEE / SAT scores
Symbiosis International University|SIU|Deemed University|deemed|Maharashtra|Pune|ug;pg;phd|management;law;design-arch;arts-humanities|SET and other tests
Christ University|Christ|Deemed University|deemed|Karnataka|Bengaluru|ug;pg;phd|arts-humanities;commerce;science;law|Christ University Entrance Test
National Institute of Design|NID|Design/Architecture Institute|central|Gujarat|Ahmedabad|ug;pg|design-arch|B.Des and M.Des via NID DAT (campus also at Vijayawada, Andhra Pradesh)
National Institute of Fashion Technology|NIFT|Design/Architecture Institute|central|Delhi|Multiple campuses (incl. Hyderabad)|ug;pg|design-arch|NIFT entrance exam (written + situation test)
National Defence Academy|NDA|Defence Academy|central|Maharashtra|Pune|ug|defence|UPSC NDA exam followed by SSB interview
Indian Maritime University|IMU|Central University|central|Tamil Nadu|Chennai|ug;pg|aviation-maritime|IMU CET for maritime courses
"""
FAQS = [
("What documents are needed for admission?","Typically: Class 10 and 12 marks memos, transfer certificate (TC), migration certificate for other boards, caste and income / EWS certificates if claiming reservation, Aadhaar, passport photos, and the rank card of the entrance exam. Original and attested copies are checked at counselling."),
("Can I take admission after a gap year?","Yes. Most courses and entrance exams have no gap-year bar, but check age limits (for example NDA, UPSC) and the minimum-marks rule. Keep proof of the qualifying exam and any bridge courses you did."),
("What is the difference between a central, state, deemed and private university?","Central universities are set up by Parliament and funded by the Centre (admission mostly via CUET). State universities are created by state laws and affiliate local colleges. Deemed universities get UGC deemed status and conduct their own admissions. Private universities are set up by state acts. All must be UGC-recognised, and technical courses need AICTE approval."),
("How can I verify that a college or course is approved?","Check the UGC university lists, AICTE approved institutes for engineering/management/pharmacy, NMC for medicine, BCI for law, INC for nursing and PCI for pharmacy, and the NAAC/NIRF pages. Avoid institutions that are not listed."),
("What is reservation in admissions?","Central institutions follow SC 15%, ST 7.5%, OBC-NCL 27%, EWS 10% and 5% horizontal reservation for persons with disabilities. States apply their own percentages and local-area (domicile) rules, so check your state notification."),
("What is lateral entry?","Diploma/ITI holders can join B.Tech directly in the second year through ECET (AP/TS) or LEET, and B.Sc graduates can also enter engineering through ECET in some states."),
("What scholarships are available?","National Scholarship Portal schemes (Post-Matric for SC/ST/OBC/minority, Central Sector, PM-YASASVI), AICTE Pragati and Saksham, state fee reimbursement for eligible categories, and merit scholarships at many universities. Apply early on the official portals."),
("How does counselling work?","After the result you register, pay the fee, fill college and course choices (web options), get a seat allotment, report with documents and fees, and can float or slide in later rounds. JoSAA, MCC and the state councils each run it with their own schedule."),
("Is distance or open education valid?","Degrees from UGC-DEB recognised open and distance universities such as IGNOU are valid for jobs and higher studies. Always check the recognition for your specific programme."),
("Which stream should I choose after Class 10?","Choose by your interests and strengths: MPC for engineering and science, BiPC for medicine and life sciences, MEC/CEC for commerce, HEC for arts and civil services. Polytechnic and ITI give job skills early. Use Career Compass to see what suits your interests."),
("Can I switch streams after Class 12?","Often yes. Many degrees such as BA, BBA, B.Com, BCA and some B.Sc accept any stream; MBBS needs Biology and B.Tech needs Maths. Use eligibility check in this desk."),
("What is the minimum percentage for B.Tech?","Central routes usually need about 75% in Class 12 (65% for SC/ST) or top-20 percentile; many state and private colleges need 45-60% with Physics and Maths. Always read the current notification."),
("What is migration or transfer certificate?","The TC shows you left your school/college and is mandatory at admission. A migration certificate is needed when you move from one board or university to another."),
("Are there age limits?","Most degree courses have none, but UPSC, NDA, CDS, AFCAT, Agniveer and some professional exams have strict age limits and attempt limits."),
("What are education loans?","Banks give loans for approved courses through the Vidya Lakshmi portal; government interest subsidy schemes exist for eligible families. Compare interest, moratorium and collateral rules."),
("What is the difference between a diploma and ITI?","ITI is a 1-2 year trade course after Class 8/10 under NCVT/SCVT, while a polytechnic diploma is a 3-year engineering course after Class 10 with lateral entry to B.Tech."),
("How do I choose between college and branch?","If you are sure about a field, prefer the branch; otherwise prefer a well-recognised college with good placements and NAAC/NBA accreditation. Check faculty, labs and alumni results."),
("Can girls and minorities get special support?","Yes: AICTE Pragati for girls, minority scholarships, and fee waivers in many states. Women's universities also exist in several states."),
("What is the validity of an entrance score?","Most scores are valid for one admission year only (GATE scores are valid for three years). Check each exam's brochure."),
("Where can I get official updates?","Always use official websites such as the NTA, JoSAA, MCC, UGC, AICTE and your state's higher-education council."),
]
