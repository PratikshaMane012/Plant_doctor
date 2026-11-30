"""
Disease information in three languages: English (en), Hindi (hi), Marathi (mr).

The model only outputs a class label such as "Tomato___Early_blight".
This file turns that label into a crop name, a disease name, its symptoms
and simple remedies that a farmer can follow, in the chosen language.
"""

LANGS = {"en": "English", "hi": "हिन्दी", "mr": "मराठी"}

CROPS = {
    "corn":   {"en": "Corn (Maize)", "hi": "मक्का", "mr": "मका"},
    "pepper": {"en": "Bell Pepper (Capsicum)", "hi": "शिमला मिर्च", "mr": "ढोबळी मिरची"},
    "potato": {"en": "Potato", "hi": "आलू", "mr": "बटाटा"},
    "tomato": {"en": "Tomato", "hi": "टमाटर", "mr": "टोमॅटो"},
    "unknown": {"en": "Unknown crop", "hi": "अज्ञात फसल", "mr": "अज्ञात पीक"},
}

CAUSES = {
    "fungus":      {"en": "Fungus", "hi": "फफूंद", "mr": "बुरशी"},
    "bacteria":    {"en": "Bacteria", "hi": "जीवाणु", "mr": "जिवाणू"},
    "virus":       {"en": "Virus", "hi": "विषाणु", "mr": "विषाणू"},
    "pest":        {"en": "Pest (mite)", "hi": "कीट (माइट)", "mr": "कीड (कोळी)"},
    "water_mould": {"en": "Water mould (fungus-like)", "hi": "वॉटर मोल्ड (फफूंद जैसा)", "mr": "वॉटर मोल्ड (बुरशीसारखा)"},
    "none":        {"en": "None", "hi": "कोई नहीं", "mr": "काहीही नाही"},
}

NOTE = {
    "en": "Use any pesticide only at the dose written on its label. For serious cases, contact your local agriculture officer or Krishi Vigyan Kendra (KVK).",
    "hi": "किसी भी दवा का उपयोग केवल उसके लेबल पर लिखी मात्रा के अनुसार करें। गंभीर स्थिति में अपने नज़दीकी कृषि अधिकारी या कृषि विज्ञान केंद्र (KVK) से संपर्क करें।",
    "mr": "कोणतेही औषध फक्त त्याच्या लेबलवर दिलेल्या प्रमाणातच वापरा. गंभीर परिस्थितीत जवळच्या कृषी अधिकाऱ्याशी किंवा कृषी विज्ञान केंद्राशी (KVK) संपर्क साधा.",
}

# ---------------------------------------------------------------- diseases
_BACTERIAL_SPOT = {
    "name": {"en": "Bacterial Spot", "hi": "जीवाणु धब्बा रोग", "mr": "जिवाणूजन्य ठिपके"},
    "cause": "bacteria",
    "symptoms": {
        "en": "Small, dark, water-soaked spots on leaves that later turn brown with a yellow edge.",
        "hi": "पत्तियों पर छोटे, गहरे, पानी से भीगे जैसे धब्बे, जो बाद में पीले किनारे वाले भूरे हो जाते हैं।",
        "mr": "पानांवर लहान, गडद, पाणथळ दिसणारे ठिपके, जे नंतर पिवळ्या कडेसह तपकिरी होतात.",
    },
    "remedy": {
        "en": ["Use disease-free seed and healthy seedlings.",
               "Avoid overhead watering and remove badly infected plants.",
               "Spray copper oxychloride; repeat every 7–10 days in wet weather."],
        "hi": ["रोग-मुक्त बीज और स्वस्थ पौध का उपयोग करें।",
               "ऊपर से सिंचाई (फव्वारा) से बचें और बुरी तरह संक्रमित पौधे हटा दें।",
               "कॉपर ऑक्सीक्लोराइड का छिड़काव करें; गीले मौसम में हर 7–10 दिन पर दोहराएं।"],
        "mr": ["रोगमुक्त बियाणे आणि निरोगी रोपे वापरा.",
               "वरून (तुषार) पाणी देणे टाळा आणि जास्त रोगट झाडे उपटून टाका.",
               "कॉपर ऑक्सिक्लोराईडची फवारणी करा; ओल्या हवामानात दर 7–10 दिवसांनी पुन्हा करा."],
    },
}

_EARLY_BLIGHT = {
    "name": {"en": "Early Blight", "hi": "अगेती झुलसा", "mr": "लवकर येणारा करपा"},
    "cause": "fungus",
    "symptoms": {
        "en": "Brown spots with rings like a target, usually starting on the older, lower leaves.",
        "hi": "निशाने (टारगेट) जैसे छल्लों वाले भूरे धब्बे, जो आमतौर पर पुरानी, निचली पत्तियों से शुरू होते हैं।",
        "mr": "लक्ष्यासारखी (टार्गेट) वर्तुळे असलेले तपकिरी ठिपके, जे सहसा जुन्या, खालच्या पानांपासून सुरू होतात.",
    },
    "remedy": {
        "en": ["Pick off and destroy infected lower leaves.",
               "Spray mancozeb or chlorothalonil at the first signs.",
               "Mulch the soil, give balanced fertiliser and rotate crops."],
        "hi": ["संक्रमित निचली पत्तियां तोड़कर नष्ट करें।",
               "शुरुआती लक्षणों पर मैन्कोज़ेब या क्लोरोथैलोनिल का छिड़काव करें।",
               "मिट्टी पर मल्च बिछाएं, संतुलित खाद दें और फसल चक्र अपनाएं।"],
        "mr": ["रोगट खालची पाने तोडून नष्ट करा.",
               "सुरुवातीच्या लक्षणांवर मँकोझेब किंवा क्लोरोथॅलोनिलची फवारणी करा.",
               "जमिनीवर आच्छादन (मल्चिंग) करा, संतुलित खत द्या आणि पिकांची फेरपालट करा."],
    },
}

_LATE_BLIGHT = {
    "name": {"en": "Late Blight", "hi": "पछेती झुलसा", "mr": "उशिरा येणारा करपा"},
    "cause": "water_mould",
    "symptoms": {
        "en": "Large, dark, water-soaked patches that spread fast; white mould may appear under the leaf in damp weather.",
        "hi": "बड़े, गहरे, पानी से भीगे जैसे धब्बे जो तेज़ी से फैलते हैं; नम मौसम में पत्ती के नीचे सफ़ेद फफूंद दिख सकती है।",
        "mr": "मोठे, गडद, पाणथळ चट्टे जे झपाट्याने पसरतात; दमट हवामानात पानाखाली पांढरी बुरशी दिसू शकते.",
    },
    "remedy": {
        "en": ["Act fast: in cool, humid weather it can destroy a field within days.",
               "Uproot and destroy infected plants; do not leave them in the field.",
               "Spray metalaxyl + mancozeb; use mancozeb alone as a preventive spray."],
        "hi": ["तुरंत कार्रवाई करें: ठंडे, नम मौसम में यह कुछ ही दिनों में पूरा खेत नष्ट कर सकता है।",
               "संक्रमित पौधों को उखाड़कर नष्ट करें; उन्हें खेत में न छोड़ें।",
               "मेटालैक्सिल + मैन्कोज़ेब का छिड़काव करें; बचाव के लिए केवल मैन्कोज़ेब का छिड़काव करें।"],
        "mr": ["त्वरित उपाय करा: थंड, दमट हवामानात हा रोग काही दिवसांत संपूर्ण शेत नष्ट करू शकतो.",
               "रोगट झाडे उपटून नष्ट करा; ती शेतात तशीच ठेवू नका.",
               "मेटालॅक्सिल + मँकोझेबची फवारणी करा; प्रतिबंधासाठी फक्त मँकोझेब फवारा."],
    },
}

HEALTHY = {
    "name": {"en": "Healthy", "hi": "स्वस्थ", "mr": "निरोगी"},
    "cause": "none",
    "symptoms": {
        "en": "No signs of disease were found on this leaf.",
        "hi": "इस पत्ती पर रोग के कोई लक्षण नहीं मिले।",
        "mr": "या पानावर रोगाची कोणतीही लक्षणे आढळली नाहीत.",
    },
    "remedy": {
        "en": ["Keep checking the crop every week, especially after rain.",
               "Give balanced fertiliser and water at the base of the plant.",
               "Keep the field clean of weeds and old plant debris."],
        "hi": ["फसल की हर हफ्ते जांच करते रहें, खासकर बारिश के बाद।",
               "संतुलित खाद दें और पौधे की जड़ के पास पानी दें।",
               "खेत को खरपतवार और पुराने पौधों के अवशेषों से साफ़ रखें।"],
        "mr": ["दर आठवड्याला पिकाची पाहणी करत राहा, विशेषतः पावसानंतर.",
               "संतुलित खत द्या आणि झाडाच्या बुंध्याजवळ पाणी द्या.",
               "शेत तण आणि जुन्या पिकांच्या अवशेषांपासून स्वच्छ ठेवा."],
    },
}

UNKNOWN = {
    "name": {"en": "Unknown condition", "hi": "अज्ञात स्थिति", "mr": "अज्ञात स्थिती"},
    "cause": "none",
    "symptoms": {
        "en": "No information is stored for this class yet.",
        "hi": "इस श्रेणी के लिए अभी कोई जानकारी उपलब्ध नहीं है।",
        "mr": "या वर्गासाठी अजून कोणतीही माहिती उपलब्ध नाही.",
    },
    "remedy": {
        "en": ["Show the plant to your local agriculture officer."],
        "hi": ["पौधे को अपने नज़दीकी कृषि अधिकारी को दिखाएं।"],
        "mr": ["झाड जवळच्या कृषी अधिकाऱ्याला दाखवा."],
    },
}

DISEASES = {
    "corn:gray_leaf_spot": {
        "name": {"en": "Gray Leaf Spot", "hi": "धूसर पत्ती धब्बा", "mr": "करडा पानठिपका (ग्रे लीफ स्पॉट)"},
        "cause": "fungus",
        "symptoms": {
            "en": "Long, narrow, rectangular grey-to-tan spots running between the leaf veins.",
            "hi": "पत्ती की नसों के बीच लंबे, पतले, आयताकार धूसर-भूरे धब्बे।",
            "mr": "पानाच्या शिरांमध्ये लांब, अरुंद, आयताकृती करड्या-तपकिरी रंगाचे ठिपके.",
        },
        "remedy": {
            "en": ["Grow resistant hybrids and rotate maize with other crops.",
                   "Plough in or remove infected crop residue after harvest.",
                   "At the first signs, spray a fungicide such as azoxystrobin or propiconazole."],
            "hi": ["रोग-प्रतिरोधी संकर किस्में बोएं और मक्का का अन्य फसलों के साथ फसल चक्र अपनाएं।",
                   "कटाई के बाद संक्रमित फसल अवशेषों को जुताई कर मिट्टी में दबा दें या हटा दें।",
                   "शुरुआती लक्षण दिखते ही एज़ोक्सीस्ट्रोबिन या प्रोपिकोनाज़ोल जैसे फफूंदनाशक का छिड़काव करें।"],
            "mr": ["रोगप्रतिकारक संकरित वाण वापरा आणि मक्याची इतर पिकांसोबत फेरपालट करा.",
                   "काढणीनंतर रोगट पिकाचे अवशेष नांगरून गाडा किंवा काढून टाका.",
                   "सुरुवातीची लक्षणे दिसताच अ‍ॅझोक्सिस्ट्रोबिन किंवा प्रोपिकोनॅझोल सारख्या बुरशीनाशकाची फवारणी करा."],
        },
    },
    "corn:common_rust": {
        "name": {"en": "Common Rust", "hi": "गेरुआ रोग (कॉमन रस्ट)", "mr": "तांबेरा (कॉमन रस्ट)"},
        "cause": "fungus",
        "symptoms": {
            "en": "Small, raised, powdery reddish-brown pustules on both sides of the leaf.",
            "hi": "पत्ती के दोनों ओर छोटे, उभरे हुए, पाउडर जैसे लाल-भूरे फफोले।",
            "mr": "पानाच्या दोन्ही बाजूंना लहान, उंचावलेले, भुकटीसारखे लालसर-तपकिरी फोड.",
        },
        "remedy": {
            "en": ["Grow rust-resistant hybrids.",
                   "Remove self-sown maize plants and weeds around the field.",
                   "If pustules spread quickly, spray mancozeb or propiconazole."],
            "hi": ["गेरुआ-प्रतिरोधी संकर किस्में उगाएं।",
                   "खेत के आसपास अपने-आप उगे मक्का के पौधे और खरपतवार हटा दें।",
                   "यदि फफोले तेज़ी से फैलें, तो मैन्कोज़ेब या प्रोपिकोनाज़ोल का छिड़काव करें।"],
            "mr": ["तांबेरा-प्रतिकारक संकरित वाण लावा.",
                   "शेताभोवती आपोआप उगवलेली मक्याची रोपे आणि तण काढून टाका.",
                   "फोड झपाट्याने पसरत असल्यास मँकोझेब किंवा प्रोपिकोनॅझोलची फवारणी करा."],
        },
    },
    "corn:northern_leaf_blight": {
        "name": {"en": "Northern Leaf Blight", "hi": "उत्तरी पत्ती झुलसा (टर्सिकम ब्लाइट)", "mr": "पानांवरील करपा (टर्सिकम ब्लाइट)"},
        "cause": "fungus",
        "symptoms": {
            "en": "Long, cigar-shaped, grey-green to tan lesions on the leaves.",
            "hi": "पत्तियों पर लंबे, सिगार के आकार के धूसर-हरे से भूरे घाव।",
            "mr": "पानांवर लांब, सिगारच्या आकाराचे करडे-हिरवे ते तपकिरी चट्टे.",
        },
        "remedy": {
            "en": ["Use resistant hybrids and practise crop rotation.",
                   "Bury or remove crop residue after harvest.",
                   "Spray mancozeb at the first signs and repeat after 10–15 days if needed."],
            "hi": ["प्रतिरोधी संकर किस्में अपनाएं और फसल चक्र अपनाएं।",
                   "कटाई के बाद फसल अवशेषों को मिट्टी में दबाएं या हटा दें।",
                   "शुरुआती लक्षणों पर मैन्कोज़ेब का छिड़काव करें और ज़रूरत हो तो 10–15 दिन बाद दोहराएं।"],
            "mr": ["प्रतिकारक संकरित वाण वापरा आणि पिकांची फेरपालट करा.",
                   "काढणीनंतर पिकाचे अवशेष जमिनीत गाडा किंवा काढून टाका.",
                   "सुरुवातीच्या लक्षणांवर मँकोझेबची फवारणी करा आणि गरज असल्यास 10–15 दिवसांनी पुन्हा करा."],
        },
    },
    "pepper:bacterial_spot": _BACTERIAL_SPOT,
    "potato:early_blight": _EARLY_BLIGHT,
    "potato:late_blight": _LATE_BLIGHT,
    "tomato:bacterial_spot": _BACTERIAL_SPOT,
    "tomato:early_blight": _EARLY_BLIGHT,
    "tomato:late_blight": _LATE_BLIGHT,
    "tomato:leaf_mold": {
        "name": {"en": "Leaf Mould", "hi": "पत्ती फफूंद (लीफ मोल्ड)", "mr": "पानांवरील बुरशी (लीफ मोल्ड)"},
        "cause": "fungus",
        "symptoms": {
            "en": "Pale yellow patches on top of the leaf with olive-green velvety mould underneath.",
            "hi": "पत्ती के ऊपर हल्के पीले धब्बे और नीचे जैतूनी-हरी मखमली फफूंद।",
            "mr": "पानाच्या वरच्या बाजूला फिकट पिवळे चट्टे आणि खालच्या बाजूला ऑलिव्ह-हिरवी मखमली बुरशी.",
        },
        "remedy": {
            "en": ["Improve air flow: give plants space and prune extra leaves.",
                   "Reduce humidity and avoid wetting the leaves (especially in polyhouses).",
                   "Spray chlorothalonil or mancozeb if it spreads."],
            "hi": ["हवा का प्रवाह बढ़ाएं: पौधों के बीच दूरी रखें और अतिरिक्त पत्तियां छांटें।",
                   "नमी कम करें और पत्तियों को गीला न करें (खासकर पॉलीहाउस में)।",
                   "फैलने पर क्लोरोथैलोनिल या मैन्कोज़ेब का छिड़काव करें।"],
            "mr": ["हवा खेळती ठेवा: झाडांमध्ये अंतर ठेवा आणि जास्तीची पाने छाटा.",
                   "आर्द्रता कमी करा आणि पाने ओली करू नका (विशेषतः पॉलीहाऊसमध्ये).",
                   "प्रसार वाढल्यास क्लोरोथॅलोनिल किंवा मँकोझेबची फवारणी करा."],
        },
    },
    "tomato:septoria_leaf_spot": {
        "name": {"en": "Septoria Leaf Spot", "hi": "सेप्टोरिया पत्ती धब्बा", "mr": "सेप्टोरिया पानठिपके"},
        "cause": "fungus",
        "symptoms": {
            "en": "Many small round spots with a grey-white centre and dark border, starting on lower leaves.",
            "hi": "बहुत सारे छोटे, गोल धब्बे जिनका बीच का भाग धूसर-सफ़ेद और किनारा गहरा होता है; निचली पत्तियों से शुरू।",
            "mr": "राखाडी-पांढरा मध्यभाग आणि गडद कडा असलेले अनेक लहान गोल ठिपके; खालच्या पानांपासून सुरुवात.",
        },
        "remedy": {
            "en": ["Remove infected lower leaves and keep the field free of plant debris.",
                   "Mulch and water at the base so soil does not splash onto leaves.",
                   "Spray chlorothalonil or mancozeb at regular intervals."],
            "hi": ["संक्रमित निचली पत्तियां हटाएं और खेत को पौधों के अवशेषों से साफ़ रखें।",
                   "मल्च बिछाएं और जड़ के पास पानी दें ताकि मिट्टी उछलकर पत्तियों पर न पड़े।",
                   "नियमित अंतराल पर क्लोरोथैलोनिल या मैन्कोज़ेब का छिड़काव करें।"],
            "mr": ["रोगट खालची पाने काढा आणि शेत पिकांच्या अवशेषांपासून स्वच्छ ठेवा.",
                   "आच्छादन करा आणि बुंध्याजवळ पाणी द्या, जेणेकरून माती उडून पानांवर पडणार नाही.",
                   "नियमित अंतराने क्लोरोथॅलोनिल किंवा मँकोझेबची फवारणी करा."],
        },
    },
    "tomato:spider_mites": {
        "name": {"en": "Spider Mites (Two-spotted)", "hi": "लाल मकड़ी (स्पाइडर माइट)", "mr": "लाल कोळी (स्पायडर माइट)"},
        "cause": "pest",
        "symptoms": {
            "en": "Tiny yellow-white dots on leaves and fine webbing underneath; leaves turn bronze and dry.",
            "hi": "पत्तियों पर छोटे पीले-सफ़ेद बिंदु और नीचे बारीक जाला; पत्तियां कांसे जैसी होकर सूख जाती हैं।",
            "mr": "पानांवर बारीक पिवळसर-पांढरे ठिपके आणि खालच्या बाजूला बारीक जाळे; पाने तांबूस होऊन सुकतात.",
        },
        "remedy": {
            "en": ["Spray a strong jet of water on the underside of leaves.",
                   "Spray neem oil (1500 ppm) or wettable sulphur.",
                   "Avoid unnecessary insecticides that kill the mites' natural enemies."],
            "hi": ["पत्तियों के निचले हिस्से पर पानी की तेज़ धार का छिड़काव करें।",
                   "नीम तेल (1500 ppm) या घुलनशील गंधक (वेटेबल सल्फर) का छिड़काव करें।",
                   "अनावश्यक कीटनाशकों से बचें जो माइट के प्राकृतिक शत्रुओं को मार देते हैं।"],
            "mr": ["पानांच्या खालच्या बाजूवर पाण्याचा जोरदार फवारा मारा.",
                   "निंबोळी तेल (1500 ppm) किंवा पाण्यात मिसळणाऱ्या गंधकाची (वेटेबल सल्फर) फवारणी करा.",
                   "कोळीच्या नैसर्गिक शत्रूंना मारणारी अनावश्यक कीटकनाशके टाळा."],
        },
    },
    "tomato:target_spot": {
        "name": {"en": "Target Spot", "hi": "टारगेट स्पॉट (लक्ष्य धब्बा)", "mr": "टार्गेट स्पॉट"},
        "cause": "fungus",
        "symptoms": {
            "en": "Brown spots with light and dark rings and a yellow halo, on leaves and fruit.",
            "hi": "पत्तियों और फलों पर हल्के-गहरे छल्लों और पीले घेरे वाले भूरे धब्बे।",
            "mr": "पानांवर आणि फळांवर फिकट-गडद वर्तुळे आणि पिवळे वलय असलेले तपकिरी ठिपके.",
        },
        "remedy": {
            "en": ["Prune lower leaves to improve air flow.",
                   "Remove and destroy crop debris after harvest.",
                   "Spray chlorothalonil or azoxystrobin when spots appear."],
            "hi": ["हवा के प्रवाह के लिए निचली पत्तियां छांटें।",
                   "कटाई के बाद फसल अवशेषों को हटाकर नष्ट करें।",
                   "धब्बे दिखने पर क्लोरोथैलोनिल या एज़ोक्सीस्ट्रोबिन का छिड़काव करें।"],
            "mr": ["हवा खेळती राहण्यासाठी खालची पाने छाटा.",
                   "काढणीनंतर पिकाचे अवशेष काढून नष्ट करा.",
                   "ठिपके दिसताच क्लोरोथॅलोनिल किंवा अ‍ॅझोक्सिस्ट्रोबिनची फवारणी करा."],
        },
    },
    "tomato:yellow_leaf_curl_virus": {
        "name": {"en": "Yellow Leaf Curl Virus", "hi": "पीला पत्ती मरोड़ विषाणु रोग", "mr": "पिवळा पान-मुरड विषाणू रोग"},
        "cause": "virus",
        "symptoms": {
            "en": "Leaves curl upward, turn yellow at the edges and stay small; plants are stunted.",
            "hi": "पत्तियां ऊपर की ओर मुड़ जाती हैं, किनारों से पीली पड़ती हैं और छोटी रह जाती हैं; पौधा बौना रह जाता है।",
            "mr": "पाने वरच्या बाजूला मुरडतात, कडांपासून पिवळी पडतात आणि लहान राहतात; झाडाची वाढ खुंटते.",
        },
        "remedy": {
            "en": ["There is no cure: uproot and destroy infected plants early.",
                   "Control whiteflies (they spread it) with yellow sticky traps and neem oil.",
                   "Use resistant varieties and raise seedlings under insect-proof net."],
            "hi": ["इसका कोई इलाज नहीं है: संक्रमित पौधों को जल्दी उखाड़कर नष्ट करें।",
                   "सफ़ेद मक्खी (जो यह रोग फैलाती है) को पीले चिपचिपे ट्रैप और नीम तेल से नियंत्रित करें।",
                   "प्रतिरोधी किस्में लगाएं और पौध को कीट-रोधी जाली के नीचे तैयार करें।"],
            "mr": ["यावर उपचार नाही: रोगट झाडे लवकर उपटून नष्ट करा.",
                   "पांढरी माशी (जी हा रोग पसरवते) पिवळे चिकट सापळे आणि निंबोळी तेलाने नियंत्रित करा.",
                   "प्रतिकारक वाण वापरा आणि रोपे कीटकरोधक जाळीखाली तयार करा."],
        },
    },
    "tomato:mosaic_virus": {
        "name": {"en": "Mosaic Virus", "hi": "मोज़ेक विषाणु रोग", "mr": "मोझॅक विषाणू रोग"},
        "cause": "virus",
        "symptoms": {
            "en": "Light and dark green mottled pattern on leaves; leaves may be curled or distorted.",
            "hi": "पत्तियों पर हल्के और गहरे हरे रंग का चितकबरा पैटर्न; पत्तियां मुड़ी या विकृत हो सकती हैं।",
            "mr": "पानांवर फिकट आणि गडद हिरव्या रंगाचे चट्टेदार नक्षीकाम; पाने मुरडलेली किंवा वेडीवाकडी होऊ शकतात.",
        },
        "remedy": {
            "en": ["There is no cure: remove and destroy infected plants.",
                   "It spreads by touch: wash hands and disinfect tools; avoid tobacco near plants.",
                   "Use certified virus-free seed and resistant varieties."],
            "hi": ["इसका कोई इलाज नहीं है: संक्रमित पौधों को हटाकर नष्ट करें।",
                   "यह छूने से फैलता है: हाथ धोएं और औज़ारों को कीटाणुरहित करें; पौधों के पास तंबाकू का उपयोग न करें।",
                   "प्रमाणित विषाणु-मुक्त बीज और प्रतिरोधी किस्मों का उपयोग करें।"],
            "mr": ["यावर उपचार नाही: रोगट झाडे काढून नष्ट करा.",
                   "हा रोग स्पर्शाने पसरतो: हात धुवा आणि अवजारे निर्जंतुक करा; झाडांजवळ तंबाखू वापरू नका.",
                   "प्रमाणित विषाणूमुक्त बियाणे आणि प्रतिकारक वाण वापरा."],
        },
    },
}

# ---------------------------------------------------------------- label -> info
# PlantVillage labels are written slightly differently in different copies
# (e.g. "Corn___Common_rust" vs "Corn_(maize)___Common_rust_"), so we match by keywords.
_CROP_WORDS = [("corn", "corn"), ("maize", "corn"), ("pepper", "pepper"),
               ("potato", "potato"), ("tomato", "tomato")]
_DISEASE_WORDS = [("healthy", "healthy"), ("cercospora", "gray_leaf_spot"), ("gray", "gray_leaf_spot"),
                  ("rust", "common_rust"), ("northern", "northern_leaf_blight"),
                  ("bacterial", "bacterial_spot"), ("early", "early_blight"), ("late", "late_blight"),
                  ("mold", "leaf_mold"), ("septoria", "septoria_leaf_spot"), ("spider", "spider_mites"),
                  ("target", "target_spot"), ("curl", "yellow_leaf_curl_virus"), ("mosaic", "mosaic_virus")]


def parse_label(label):
    """'Tomato___Early_blight' -> ('tomato', 'early_blight')"""
    text = label.lower()
    crop_part = text.split("___")[0]
    crop = next((c for word, c in _CROP_WORDS if word in crop_part), "unknown")
    disease_part = text.split("___")[-1]
    disease = next((d for word, d in _DISEASE_WORDS if word in disease_part), "unknown")
    return crop, disease


def get_info(label):
    """Everything the app needs to show for one predicted label."""
    crop, disease = parse_label(label)
    if disease == "healthy":
        data = HEALTHY
    else:
        data = DISEASES.get(f"{crop}:{disease}", UNKNOWN)
    return {
        "label": label,
        "crop_key": crop,
        "crop": CROPS[crop],
        "healthy": disease == "healthy",
        "name": data["name"],
        "cause": CAUSES[data["cause"]],
        "symptoms": data["symptoms"],
        "remedy": data["remedy"],
        "note": NOTE,
    }


# ---------------------------------------------------------------- app text
UI = {
    "en": {
        "title": "🌿 Plant Doctor",
        "subtitle": "Offline leaf disease detection for corn, bell pepper, potato and tomato",
        "choose_source": "How do you want to add the leaf photo?",
        "upload": "Upload a photo",
        "camera": "Take a photo",
        "tip": "Tip: photograph one leaf, close up, in daylight.",
        "result": "Result",
        "crop": "Crop",
        "cause": "Cause",
        "confidence": "Confidence",
        "symptoms": "Symptoms",
        "remedy": "What to do",
        "others": "Other possibilities",
        "low_conf": "The model is not very sure. Take a clearer, close-up photo of a single leaf and try again.",
        "healthy_msg": "Good news: the leaf looks healthy!",
        "disease_msg": "Disease detected",
        "time": "Analysed in {ms} ms, fully offline",
        "no_model": "Model file not found. Train the model with the Colab notebook and copy plant_disease_model.tflite and labels.txt into the model folder.",
        "footer": "Plant Doctor · EDI Project 1 · VIT Pune",
    },
    "hi": {
        "title": "🌿 पौधा डॉक्टर",
        "subtitle": "मक्का, शिमला मिर्च, आलू और टमाटर के पत्ती रोगों की ऑफ़लाइन पहचान",
        "choose_source": "पत्ती की फोटो कैसे जोड़ना चाहते हैं?",
        "upload": "फोटो अपलोड करें",
        "camera": "फोटो खींचें",
        "tip": "सुझाव: एक ही पत्ती की, पास से, दिन की रोशनी में फोटो लें।",
        "result": "परिणाम",
        "crop": "फसल",
        "cause": "कारण",
        "confidence": "विश्वसनीयता",
        "symptoms": "लक्षण",
        "remedy": "क्या करें",
        "others": "अन्य संभावनाएं",
        "low_conf": "मॉडल पूरी तरह निश्चित नहीं है। एक पत्ती की साफ़, पास से ली गई फोटो के साथ फिर से प्रयास करें।",
        "healthy_msg": "अच्छी खबर: पत्ती स्वस्थ दिख रही है!",
        "disease_msg": "रोग पाया गया",
        "time": "{ms} मि.से. में विश्लेषण, पूरी तरह ऑफ़लाइन",
        "no_model": "मॉडल फ़ाइल नहीं मिली। Colab नोटबुक से मॉडल ट्रेन करें और plant_disease_model.tflite तथा labels.txt को model फ़ोल्डर में कॉपी करें।",
        "footer": "पौधा डॉक्टर · EDI प्रोजेक्ट 1 · VIT पुणे",
    },
    "mr": {
        "title": "🌿 पीक डॉक्टर",
        "subtitle": "मका, ढोबळी मिरची, बटाटा आणि टोमॅटोच्या पानांवरील रोगांची ऑफलाइन ओळख",
        "choose_source": "पानाचा फोटो कसा जोडायचा आहे?",
        "upload": "फोटो अपलोड करा",
        "camera": "फोटो काढा",
        "tip": "टीप: एकाच पानाचा, जवळून, दिवसाच्या उजेडात फोटो घ्या.",
        "result": "निकाल",
        "crop": "पीक",
        "cause": "कारण",
        "confidence": "खात्री",
        "symptoms": "लक्षणे",
        "remedy": "काय करावे",
        "others": "इतर शक्यता",
        "low_conf": "मॉडेलला पुरेशी खात्री नाही. एकाच पानाचा स्पष्ट, जवळून घेतलेला फोटो घेऊन पुन्हा प्रयत्न करा.",
        "healthy_msg": "आनंदाची बातमी: पान निरोगी दिसत आहे!",
        "disease_msg": "रोग आढळला",
        "time": "{ms} मि.से. मध्ये विश्लेषण, पूर्णपणे ऑफलाइन",
        "no_model": "मॉडेल फाइल सापडली नाही. Colab नोटबुकने मॉडेल ट्रेन करा आणि plant_disease_model.tflite व labels.txt फाइल्स model फोल्डरमध्ये कॉपी करा.",
        "footer": "पीक डॉक्टर · EDI प्रोजेक्ट 1 · VIT पुणे",
    },
}
