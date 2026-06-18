"""Seed data for shock_cards table — 30 cards across 4 categories."""

SHOCK_CARDS = [
    # ── MARKET (8 cards) ──
    {
        "title": "Sensex Crashes 8%",
        "description_en": "Global selloff triggers an 8% crash in the Indian stock market. Equity portfolios take a significant hit.",
        "description_hi": "वैश्विक बिकवाली से भारतीय शेयर बाजार में 8% की गिरावट। इक्विटी पोर्टफोलियो को बड़ा नुकसान।",
        "description_mr": "जागतिक विक्रीमुळे भारतीय शेअर बाजारात 8% घसरण। इक्विटी पोर्टफोलिओला मोठा फटका.",
        "description_kn": "ಜಾಗತಿಕ ಮಾರಾಟದಿಂದ ಭಾರತೀಯ ಷೇರು ಮಾರುಕಟ್ಟೆ 8% ಕುಸಿತ.",
        "category": "market", "growth_impact": -0.15, "safety_impact": 0.02, "rainy_day_impact": 0.01,
        "persona_relevance": ["salary", "business"], "severity": "severe"
    },
    {
        "title": "Market Rally +12%",
        "description_en": "Strong quarterly earnings drive a 12% market rally. Growth investments surge.",
        "description_hi": "मजबूत तिमाही नतीजों से बाजार में 12% की तेजी। ग्रोथ निवेश में उछाल।",
        "description_mr": "मजबूत तिमाही निकालांमुळे बाजारात 12% तेजी. ग्रोथ गुंतवणुकीत उसळी.",
        "description_kn": "ಬಲವಾದ ತ್ರೈಮಾಸಿಕ ಫಲಿತಾಂಶಗಳಿಂದ ಮಾರುಕಟ್ಟೆ 12% ಏರಿಕೆ.",
        "category": "market", "growth_impact": 0.12, "safety_impact": 0.01, "rainy_day_impact": 0.02,
        "persona_relevance": ["salary", "freelance"], "severity": "moderate"
    },
    {
        "title": "FII Pullout",
        "description_en": "Foreign institutional investors pull ₹20,000 crore from Indian markets in a single week.",
        "description_hi": "विदेशी संस्थागत निवेशकों ने एक सप्ताह में भारतीय बाजारों से ₹20,000 करोड़ निकाले।",
        "description_mr": "विदेशी संस्थागत गुंतवणूकदारांनी एका आठवड्यात ₹20,000 कोटी काढले.",
        "description_kn": "ವಿದೇಶಿ ಸಂಸ್ಥಾಗತ ಹೂಡಿಕೆದಾರರು ₹20,000 ಕೋಟಿ ಹಿಂತೆಗೆದುಕೊಂಡರು.",
        "category": "market", "growth_impact": -0.10, "safety_impact": 0.01, "rainy_day_impact": 0.00,
        "persona_relevance": ["salary", "business"], "severity": "moderate"
    },
    {
        "title": "IPO Boom",
        "description_en": "A wave of successful IPOs drives retail investor enthusiasm. Small-cap stocks surge 15%.",
        "description_hi": "सफल आईपीओ की लहर से खुदरा निवेशकों में उत्साह। स्मॉल-कैप स्टॉक 15% बढ़े।",
        "description_mr": "यशस्वी आयपीओ लाटेने रिटेल गुंतवणूकदारांमध्ये उत्साह. स्मॉल-कॅप 15% वाढले.",
        "description_kn": "ಯಶಸ್ವಿ ಐಪಿಒ ಅಲೆ ಚಿಲ್ಲರೆ ಹೂಡಿಕೆದಾರರ ಉತ್ಸಾಹ ಹೆಚ್ಚಿಸಿತು.",
        "category": "market", "growth_impact": 0.08, "safety_impact": 0.00, "rainy_day_impact": 0.01,
        "persona_relevance": ["salary", "freelance"], "severity": "mild"
    },
    {
        "title": "Rupee Falls to ₹90/$",
        "description_en": "Indian rupee weakens to ₹90 per dollar. Import costs rise, inflation fears grow.",
        "description_hi": "भारतीय रुपया 90 प्रति डॉलर पर कमजोर। आयात लागत बढ़ी, मुद्रास्फीति का डर।",
        "description_mr": "रुपया 90 प्रति डॉलर. आयात खर्च वाढला, महागाईची भीती.",
        "description_kn": "ರೂಪಾಯಿ $90ಕ್ಕೆ ಕುಸಿತ. ಆಮದು ವೆಚ್ಚ ಏರಿಕೆ.",
        "category": "market", "growth_impact": -0.05, "safety_impact": 0.03, "rainy_day_impact": -0.02,
        "persona_relevance": ["business", "gig"], "severity": "moderate"
    },
    {
        "title": "Gold Prices Surge 20%",
        "description_en": "Global uncertainty drives gold to all-time highs. Gold investors see major gains.",
        "description_hi": "वैश्विक अनिश्चितता से सोना रिकॉर्ड ऊंचाई पर। सोने के निवेशकों को बड़ा फायदा।",
        "description_mr": "जागतिक अनिश्चिततेमुळे सोने विक्रमी उच्चांकावर.",
        "description_kn": "ಜಾಗತಿಕ ಅನಿಶ್ಚಿತತೆ ಚಿನ್ನದ ಬೆಲೆ ದಾಖಲೆ ಮಟ್ಟಕ್ಕೆ.",
        "category": "market", "growth_impact": -0.03, "safety_impact": 0.10, "rainy_day_impact": 0.02,
        "persona_relevance": ["farming", "salary"], "severity": "moderate"
    },
    {
        "title": "IT Sector Layoffs",
        "description_en": "Major IT companies announce 10% workforce reduction. Tech stocks fall sharply.",
        "description_hi": "प्रमुख आईटी कंपनियों ने 10% कर्मचारी कटौती की घोषणा की। टेक शेयर गिरे।",
        "description_mr": "मोठ्या आयटी कंपन्यांनी 10% कर्मचारी कपात जाहीर केली.",
        "description_kn": "ಪ್ರಮುಖ ಐಟಿ ಕಂಪನಿಗಳು 10% ಉದ್ಯೋಗ ಕಡಿತ ಘೋಷಿಸಿದವು.",
        "category": "market", "growth_impact": -0.08, "safety_impact": 0.01, "rainy_day_impact": 0.00,
        "persona_relevance": ["salary", "freelance"], "severity": "moderate"
    },
    {
        "title": "Crypto Market Crash",
        "description_en": "Bitcoin drops 40% in a week. Crypto-heavy portfolios devastated.",
        "description_hi": "बिटकॉइन एक सप्ताह में 40% गिरा। क्रिप्टो पोर्टफोलियो तबाह।",
        "description_mr": "बिटकॉइन एका आठवड्यात 40% घसरला.",
        "description_kn": "ಬಿಟ್‌ಕಾಯಿನ್ ಒಂದು ವಾರದಲ್ಲಿ 40% ಕುಸಿತ.",
        "category": "market", "growth_impact": -0.20, "safety_impact": 0.05, "rainy_day_impact": 0.02,
        "persona_relevance": ["freelance", "gig"], "severity": "severe"
    },

    # ── PERSONAL (8 cards) ──
    {
        "title": "Medical Emergency ₹50K",
        "description_en": "Unexpected hospital bill of ₹50,000. Immediate cash needed from liquid funds.",
        "description_hi": "अचानक ₹50,000 का अस्पताल बिल। लिक्विड फंड से तुरंत नकदी की जरूरत।",
        "description_mr": "अचानक ₹50,000 हॉस्पिटल बिल. लिक्विड फंडातून तात्काळ रोख हवी.",
        "description_kn": "ಅನಿರೀಕ್ಷಿತ ₹50,000 ಆಸ್ಪತ್ರೆ ಬಿಲ್.",
        "category": "personal", "growth_impact": 0.00, "safety_impact": 0.02, "rainy_day_impact": -0.15,
        "persona_relevance": ["gig", "farming", "salary"], "severity": "severe"
    },
    {
        "title": "Wedding Expense",
        "description_en": "Family wedding requires ₹2 lakh contribution. Savings under pressure.",
        "description_hi": "पारिवारिक शादी में ₹2 लाख का योगदान। बचत पर दबाव।",
        "description_mr": "कौटुंबिक लग्नासाठी ₹2 लाख. बचतीवर ताण.",
        "description_kn": "ಕುಟುಂಬ ಮದುವೆಗೆ ₹2 ಲಕ್ಷ ಕೊಡುಗೆ ಬೇಕು.",
        "category": "personal", "growth_impact": 0.00, "safety_impact": -0.05, "rainy_day_impact": -0.10,
        "persona_relevance": ["salary", "farming", "gig"], "severity": "moderate"
    },
    {
        "title": "Vehicle Breakdown",
        "description_en": "Your work vehicle needs ₹15,000 in urgent repairs. No insurance coverage.",
        "description_hi": "कार्य वाहन की ₹15,000 की तत्काल मरम्मत। बीमा कवर नहीं।",
        "description_mr": "कामाच्या वाहनाची ₹15,000 तातडी दुरुस्ती. विमा कव्हर नाही.",
        "description_kn": "ಕೆಲಸದ ವಾಹನಕ್ಕೆ ₹15,000 ತುರ್ತು ದುರಸ್ತಿ.",
        "category": "personal", "growth_impact": 0.00, "safety_impact": -0.02, "rainy_day_impact": -0.08,
        "persona_relevance": ["gig", "farming"], "severity": "mild"
    },
    {
        "title": "Salary Bonus +₹1L",
        "description_en": "You receive an unexpected performance bonus of ₹1 lakh. How will you allocate it?",
        "description_hi": "₹1 लाख का अप्रत्याशित प्रदर्शन बोनस मिला।",
        "description_mr": "₹1 लाख अनपेक्षित कामगिरी बोनस मिळाला.",
        "description_kn": "₹1 ಲಕ್ಷ ಅನಿರೀಕ್ಷಿತ ಕಾರ್ಯಕ್ಷಮತೆ ಬೋನಸ್.",
        "category": "personal", "growth_impact": 0.05, "safety_impact": 0.03, "rainy_day_impact": 0.05,
        "persona_relevance": ["salary"], "severity": "mild"
    },
    {
        "title": "Child's School Fee Due",
        "description_en": "Annual school fees of ₹80,000 are due next month. Need to plan liquid funds.",
        "description_hi": "अगले महीने ₹80,000 की वार्षिक स्कूल फीस देनी है।",
        "description_mr": "पुढील महिन्यात ₹80,000 वार्षिक शाळेची फी भरायची आहे.",
        "description_kn": "ಮುಂದಿನ ತಿಂಗಳು ₹80,000 ವಾರ್ಷಿಕ ಶಾಲಾ ಶುಲ್ಕ ಕಟ್ಟಬೇಕು.",
        "category": "personal", "growth_impact": 0.00, "safety_impact": -0.03, "rainy_day_impact": -0.10,
        "persona_relevance": ["salary", "business", "farming"], "severity": "moderate"
    },
    {
        "title": "Phone Scam — ₹20K Lost",
        "description_en": "A family member falls for a phone scam and loses ₹20,000 from their bank account.",
        "description_hi": "परिवार का सदस्य फोन स्कैम में ₹20,000 गंवा बैठा।",
        "description_mr": "कुटुंबातील सदस्य फोन घोटाळ्यात ₹20,000 गमावतो.",
        "description_kn": "ಕುಟುಂಬ ಸದಸ್ಯ ಫೋನ್ ವಂಚನೆಗೆ ₹20,000 ಕಳೆದುಕೊಂಡರು.",
        "category": "personal", "growth_impact": 0.00, "safety_impact": -0.02, "rainy_day_impact": -0.08,
        "persona_relevance": ["salary", "gig", "farming"], "severity": "moderate"
    },
    {
        "title": "Freelance Client Pays Late",
        "description_en": "A major client delays payment by 3 months. Cash flow severely impacted.",
        "description_hi": "एक बड़े ग्राहक ने भुगतान 3 महीने देरी से किया। नकदी प्रवाह बुरी तरह प्रभावित।",
        "description_mr": "मोठ्या क्लायंटने पेमेंट 3 महिने उशीरा केले.",
        "description_kn": "ದೊಡ್ಡ ಗ್ರಾಹಕ ಪಾವತಿ 3 ತಿಂಗಳು ತಡ ಮಾಡಿದ.",
        "category": "personal", "growth_impact": -0.03, "safety_impact": 0.00, "rainy_day_impact": -0.12,
        "persona_relevance": ["freelance", "business"], "severity": "moderate"
    },
    {
        "title": "Side Income Starts",
        "description_en": "You start earning ₹8,000/month from a side hustle. Extra income to invest.",
        "description_hi": "साइड हसल से ₹8,000/महीना कमाना शुरू। निवेश के लिए अतिरिक्त आय।",
        "description_mr": "साइड हसलमधून ₹8,000/महिना कमाई सुरू.",
        "description_kn": "ಹೆಚ್ಚುವರಿ ಕೆಲಸದಿಂದ ₹8,000/ತಿಂಗಳು ಗಳಿಕೆ ಆರಂಭ.",
        "category": "personal", "growth_impact": 0.03, "safety_impact": 0.02, "rainy_day_impact": 0.04,
        "persona_relevance": ["gig", "salary"], "severity": "mild"
    },

    # ── POLICY (7 cards) ──
    {
        "title": "RBI Rate Cut — FD Rates Drop",
        "description_en": "RBI cuts repo rate by 50 bps. Fixed deposit returns drop to 5.5%.",
        "description_hi": "RBI ने रेपो रेट 50 बेसिस प्वाइंट घटाया। FD रिटर्न 5.5% तक गिरे।",
        "description_mr": "RBI ने रेपो दर 50 बेसिस पॉइंटने कमी केला. FD रिटर्न 5.5% वर.",
        "description_kn": "RBI ರೆಪೊ ದರ 50 ಮೂಲ ಅಂಕಗಳಷ್ಟು ಕಡಿತ.",
        "category": "policy", "growth_impact": 0.05, "safety_impact": -0.08, "rainy_day_impact": -0.03,
        "persona_relevance": ["salary", "farming"], "severity": "moderate"
    },
    {
        "title": "GST Hike on Services",
        "description_en": "GST on professional services raised from 18% to 22%. Business costs increase.",
        "description_hi": "पेशेवर सेवाओं पर GST 18% से 22% किया गया। व्यापार लागत बढ़ी।",
        "description_mr": "व्यावसायिक सेवांवर GST 18% वरून 22% वाढवला.",
        "description_kn": "ವೃತ್ತಿಪರ ಸೇವೆಗಳ GST 18% ರಿಂದ 22% ಗೆ ಏರಿಕೆ.",
        "category": "policy", "growth_impact": -0.04, "safety_impact": 0.00, "rainy_day_impact": -0.03,
        "persona_relevance": ["business", "freelance"], "severity": "mild"
    },
    {
        "title": "Fuel Subsidy Removed",
        "description_en": "Government removes fuel subsidy. Petrol price jumps ₹10/litre. Transport costs surge.",
        "description_hi": "सरकार ने ईंधन सब्सिडी हटाई। पेट्रोल ₹10/लीटर बढ़ा। परिवहन लागत बढ़ी।",
        "description_mr": "सरकारने इंधन सबसिडी काढली. पेट्रोल ₹10/लिटर वाढले.",
        "description_kn": "ಸರ್ಕಾರ ಇಂಧನ ಸಬ್ಸಿಡಿ ತೆಗೆದುಹಾಕಿತು.",
        "category": "policy", "growth_impact": -0.03, "safety_impact": 0.00, "rainy_day_impact": -0.05,
        "persona_relevance": ["gig", "farming"], "severity": "moderate"
    },
    {
        "title": "Tax Slab Revision — Lower Tax",
        "description_en": "New budget introduces lower tax slabs. Take-home pay increases for salaried workers.",
        "description_hi": "नए बजट में कम टैक्स स्लैब। वेतनभोगियों की टेक-होम पे बढ़ी।",
        "description_mr": "नवीन अर्थसंकल्पात कमी कर स्लॅब. पगारदारांचे टेक-होम पे वाढले.",
        "description_kn": "ಹೊಸ ಬಜೆಟ್‌ನಲ್ಲಿ ಕಡಿಮೆ ತೆರಿಗೆ ಸ್ಲ್ಯಾಬ್‌ಗಳು.",
        "category": "policy", "growth_impact": 0.03, "safety_impact": 0.02, "rainy_day_impact": 0.04,
        "persona_relevance": ["salary"], "severity": "mild"
    },
    {
        "title": "Crop Insurance Payout",
        "description_en": "Government crop insurance scheme pays out after verified crop loss. Safety net activated.",
        "description_hi": "सत्यापित फसल नुकसान के बाद फसल बीमा योजना का भुगतान।",
        "description_mr": "सत्यापित पीक नुकसानानंतर पीक विमा योजना भरपाई.",
        "description_kn": "ದೃಢೀಕೃತ ಬೆಳೆ ನಷ್ಟದ ನಂತರ ಬೆಳೆ ವಿಮಾ ಯೋಜನೆ ಪಾವತಿ.",
        "category": "policy", "growth_impact": 0.00, "safety_impact": 0.10, "rainy_day_impact": 0.05,
        "persona_relevance": ["farming"], "severity": "moderate"
    },
    {
        "title": "PPF Interest Rate Raised",
        "description_en": "Government raises PPF interest rate to 8.5%. Long-term savings become more attractive.",
        "description_hi": "सरकार ने PPF ब्याज दर 8.5% तक बढ़ाई। दीर्घकालिक बचत आकर्षक।",
        "description_mr": "सरकारने PPF व्याजदर 8.5% केला. दीर्घकालीन बचत आकर्षक.",
        "description_kn": "ಸರ್ಕಾರ PPF ಬಡ್ಡಿ ದರ 8.5% ಕ್ಕೆ ಹೆಚ್ಚಿಸಿತು.",
        "category": "policy", "growth_impact": -0.02, "safety_impact": 0.08, "rainy_day_impact": 0.02,
        "persona_relevance": ["salary", "farming"], "severity": "mild"
    },
    {
        "title": "Demonetization-Style Event",
        "description_en": "Government announces sudden cash withdrawal limits. Liquidity crunch for cash-dependent businesses.",
        "description_hi": "सरकार ने अचानक नकद निकासी सीमा की घोषणा की।",
        "description_mr": "सरकारने अचानक रोख निकासी मर्यादा जाहीर केली.",
        "description_kn": "ಸರ್ಕಾರ ಹಠಾತ್ ನಗದು ಹಿಂತೆಗೆತ ಮಿತಿ ಘೋಷಿಸಿತು.",
        "category": "policy", "growth_impact": -0.10, "safety_impact": 0.03, "rainy_day_impact": -0.08,
        "persona_relevance": ["business", "farming", "gig"], "severity": "severe"
    },

    # ── NATURAL (7 cards) ──
    {
        "title": "Unseasonal Hailstorm",
        "description_en": "Hailstorm destroys standing crops. Agricultural income drops 20% this season.",
        "description_hi": "ओलावृष्टि से खड़ी फसल नष्ट। इस सीजन कृषि आय 20% गिरी।",
        "description_mr": "गारपिटीने उभे पीक नष्ट. या हंगामात कृषी उत्पन्न 20% घटले.",
        "description_kn": "ಆಲಿಕಲ್ಲು ಮಳೆ ನಿಂತ ಬೆಳೆ ನಾಶ. ಈ ಋತುವಿನಲ್ಲಿ ಕೃಷಿ ಆದಾಯ 20% ಕುಸಿತ.",
        "category": "natural", "growth_impact": -0.05, "safety_impact": -0.03, "rainy_day_impact": -0.12,
        "persona_relevance": ["farming"], "severity": "severe"
    },
    {
        "title": "Monsoon Delay — 3 Weeks",
        "description_en": "Monsoon arrives 3 weeks late. Farmers face planting delays and reduced yields.",
        "description_hi": "मानसून 3 सप्ताह देरी से आया। किसानों को बुवाई में देरी और कम उपज।",
        "description_mr": "मान्सून 3 आठवडे उशीरा. शेतकऱ्यांना पेरणीला विलंब आणि कमी उत्पादन.",
        "description_kn": "ಮಾನ್ಸೂನ್ 3 ವಾರ ತಡವಾಗಿ ಬಂತು.",
        "category": "natural", "growth_impact": -0.03, "safety_impact": 0.00, "rainy_day_impact": -0.08,
        "persona_relevance": ["farming"], "severity": "moderate"
    },
    {
        "title": "Flood Damage — Urban",
        "description_en": "Urban flooding damages your home and workspace. Repair costs: ₹30,000.",
        "description_hi": "शहरी बाढ़ से घर और कार्यस्थल क्षतिग्रस्त। मरम्मत खर्च: ₹30,000।",
        "description_mr": "शहरी पुरामुळे घर आणि कामाचे ठिकाण खराब. दुरुस्ती खर्च: ₹30,000.",
        "description_kn": "ನಗರ ಪ್ರವಾಹ ಮನೆ ಮತ್ತು ಕೆಲಸದ ಸ್ಥಳ ಹಾನಿ.",
        "category": "natural", "growth_impact": 0.00, "safety_impact": -0.05, "rainy_day_impact": -0.10,
        "persona_relevance": ["salary", "gig", "business"], "severity": "moderate"
    },
    {
        "title": "Bumper Harvest",
        "description_en": "Perfect weather delivers a bumper harvest. Agricultural income up 25% this season.",
        "description_hi": "अच्छे मौसम से बंपर फसल। इस सीजन कृषि आय 25% बढ़ी।",
        "description_mr": "उत्तम हवामानामुळे बंपर पीक. या हंगामात कृषी उत्पन्न 25% वाढले.",
        "description_kn": "ಉತ್ತಮ ಹವಾಮಾನದಿಂದ ಬಂಪರ್ ಫಸಲು.",
        "category": "natural", "growth_impact": 0.05, "safety_impact": 0.03, "rainy_day_impact": 0.08,
        "persona_relevance": ["farming"], "severity": "mild"
    },
    {
        "title": "Earthquake — Property Damage",
        "description_en": "A moderate earthquake causes structural damage. Insurance claim filed but payout delayed.",
        "description_hi": "मध्यम भूकंप से संरचनात्मक क्षति। बीमा दावा दायर लेकिन भुगतान में देरी।",
        "description_mr": "मध्यम भूकंपामुळे संरचनात्मक नुकसान.",
        "description_kn": "ಮಧ್ಯಮ ಭೂಕಂಪದಿಂದ ಕಟ್ಟಡ ಹಾನಿ.",
        "category": "natural", "growth_impact": 0.00, "safety_impact": -0.08, "rainy_day_impact": -0.10,
        "persona_relevance": ["salary", "business"], "severity": "severe"
    },
    {
        "title": "Drought — Water Crisis",
        "description_en": "Severe drought leads to water crisis. Agricultural output halved. Daily costs increase.",
        "description_hi": "गंभीर सूखे से जल संकट। कृषि उत्पादन आधा। दैनिक खर्च बढ़ा।",
        "description_mr": "तीव्र दुष्काळामुळे पाणी संकट. कृषी उत्पादन निम्म्यावर.",
        "description_kn": "ತೀವ್ರ ಬರ ನೀರಿನ ಬಿಕ್ಕಟ್ಟಿಗೆ ಕಾರಣ.",
        "category": "natural", "growth_impact": -0.05, "safety_impact": -0.02, "rainy_day_impact": -0.10,
        "persona_relevance": ["farming"], "severity": "severe"
    },
    {
        "title": "Cyclone Warning — Work Disrupted",
        "description_en": "Cyclone warning leads to 5-day work disruption. Gig workers lose daily income.",
        "description_hi": "चक्रवात चेतावनी से 5 दिन काम बंद। गिग वर्कर्स की दैनिक आय गई।",
        "description_mr": "चक्रीवादळ इशारा 5 दिवस काम बंद. गिग वर्कर्सचे दैनिक उत्पन्न गेले.",
        "description_kn": "ಚಂಡಮಾರುತ ಎಚ್ಚರಿಕೆ 5 ದಿನ ಕೆಲಸ ಸ್ಥಗಿತ.",
        "category": "natural", "growth_impact": 0.00, "safety_impact": -0.02, "rainy_day_impact": -0.08,
        "persona_relevance": ["gig", "farming"], "severity": "moderate"
    },
]


async def seed_shock_cards(session):
    """Insert all shock cards into the database."""
    import json
    from app.models.shock_card import ShockCard

    for card_data in SHOCK_CARDS:
        card = ShockCard(
            title=card_data["title"],
            description_en=card_data["description_en"],
            description_hi=card_data.get("description_hi"),
            description_mr=card_data.get("description_mr"),
            description_kn=card_data.get("description_kn"),
            category=card_data["category"],
            growth_impact=card_data["growth_impact"],
            safety_impact=card_data["safety_impact"],
            rainy_day_impact=card_data["rainy_day_impact"],
            persona_relevance=json.dumps(card_data.get("persona_relevance", [])),
            severity=card_data.get("severity"),
        )
        session.add(card)

    print(f"[SEED] Added {len(SHOCK_CARDS)} shock cards.")

