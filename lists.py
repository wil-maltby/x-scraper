
# Tracked accounts
accounts_ls = [
    'https://x.com/rus',
    'https://x.com/MrBeast',
    'https://x.com/elonmusk',
    'https://x.com/BarackObama',
    'https://x.com/Cristiano',
    'https://x.com/justinbieber',
    'https://x.com/rihanna',
    'https://x.com/katyperry',
    'https://x.com/taylorswift13',
    'https://x.com/narendramodi',
    'https://x.com/realDonaldTrump',
    'https://x.com/ladygaga',
    'https://x.com/NASA',
    'https://x.com/YouTube',
    'https://x.com/KimKardashian',
    'https://x.com/EllenDeGeneres',
    'https://x.com/X',
    'https://x.com/selenagomez',
    'https://x.com/BillGates',
    'https://x.com/neymarjr',
    'https://x.com/CNN',
    'https://x.com/jtimberlake',
    'https://x.com/imVkohli',
    'https://x.com/nytimes',
    'https://x.com/britneyspears',
    'https://x.com/PMOIndia',
    'https://x.com/shakira',
    'https://x.com/ddlovato',
    'https://x.com/KingJames',
    'https://x.com/BBCBreaking',
    'https://x.com/ChampionsLeague',
    'https://x.com/jimmyfallon',
    'https://x.com/realmadrid',
    'https://x.com/espn',
    'https://x.com/SrBachchan',
    'https://x.com/FCBarcelona',
    'https://x.com/MileyCyrus',
    'https://x.com/akshaykumar',
    'https://x.com/BeingSalmanKhan',
    'https://x.com/NBA',
    'https://x.com/JLo',
    'https://x.com/iamsrk',
    'https://x.com/bts_bighit',
    'https://x.com/BrunoMars',
    'https://x.com/premierleague',
    'https://x.com/SportsCenter',
    'https://x.com/Oprah',
    'https://x.com/BBCWorld',
    'https://x.com/NiallOfficial',
    'https://x.com/KylieJenner',
    'https://x.com/sachin_rt',
    'https://x.com/Drake',
    'https://x.com/JoeBiden',
    'https://x.com/ManUtd',
    'https://x.com/Harry_Styles',
    'https://x.com/KevinHart4real',
    'https://x.com/wizkhalifa',
    'https://x.com/Louis_Tomlinson',
    'https://x.com/LilTunechi',
    'https://x.com/NFL',
    'https://x.com/AmitShah',
    'https://x.com/PlayStation',
    'https://x.com/POTUS',
    'https://x.com/LiamPayne',
    'https://x.com/instagram',
    'https://x.com/iamcardib',
    'https://x.com/SpaceX',
    'https://x.com/iHrithik',
    'https://x.com/POTUS45',
    'https://x.com/KendallJenner',
    'https://x.com/kanyewest',
    'https://x.com/chrisbrown',
    'https://x.com/HillaryClinton',
    'https://x.com/MrBeast',
    'https://x.com/Google',
    'https://x.com/Pink',
    'https://x.com/zaynmalik',
    'https://x.com/khloekardashian',
    'https://x.com/onedirection',
    'https://x.com/aliciakeys',
    'https://x.com/KAKA',
    'https://x.com/NatGeo',
    'https://x.com/NetflixBrasil',
    'https://x.com/NICKIMINAJ',
    'https://x.com/priyankachopra',
    'https://x.com/EmmaWatson',
    'https://x.com/ConanOBrien',
    'https://x.com/ArvindKejriwal',
    'https://x.com/BIGHIT_MUSIC',
    'https://x.com/TheEconomist',
    'https://x.com/whindersson',
    'https://x.com/Adele',
    'https://x.com/deepikapadukone',
    'https://x.com/myogiadityanath',
    'https://x.com/kourtneykardash',
    'https://x.com/M10',
    'https://x.com/ShawnMendes',
    'https://x.com/Reuters',
    'https://x.com/andresiniesta8',
    'https://x.com/ChelseaFC',
    'https://x.com/ActuallyNPH',
    'https://x.com/lfc'
]

# Chrome optimization arguments
chrome_args = [
    # '--headless=new',
    '--blink-settings=imagesEnabled=false',  # Disable images
    '--disk-cache-size=0',                   # Disable disk cache
    '--disable-popup-blocking',              # Disable popup windows
    '--block-popups',                        # Block all popups
    '--disable-video',                       # Disable video
    '--disable-audio',                       # Disable audio
    '--disable-plugins',                     # Disable plugins
    '--disable-extensions',                  # Disable extensions
    '--disable-notifications',               # Disable notifications
    '--disable-media-session',               # Disable media session
    '--disable-background-networking',       # Disable background network requests
    '--disable-background-timer-throttling', # Disable timers in background
    '--disable-backgrounding-occluded-windows', # Disable background processing
    '--disable-breakpad',                    # Disable crash reporting
    '--disable-client-side-phishing-detection', # Disable phishing detection
    '--disable-default-apps',                # Disable default apps
    '--disable-dev-shm-usage',              # Disable shared memory usage
    '--block-new-web-contents',             # Block new windows/tabs
    '--disable-features=TranslateUI',        # Disable translation
    '--disable-remote-fonts',
    '--disable-media-source',
    '--disable-application-cache',
    '--disable-cache',
    '--disable-auto-reload',
    '--disable-media-stream',                # Disable media streaming
    '--disable-webrtc',                      # Disable WebRTC
    '--autoplay-policy=no-user-gesture-required', # Prevent autoplay
    '--disable-accelerated-video-decode',    # Disable hardware video decoding
    '--disable-accelerated-video-encode',    # Disable hardware video encoding
    '--disable-gpu-driver-bug-workarounds',  # Disable GPU video workarounds
    '--disable-software-rasterizer',         # Disable software rendering
    '--ignore-certificate-errors',
    '--ignore-ssl-errors',
    '--no-sandbox',
    '--disable-dev-shm-usage',
    '--disable-gpu',
    '--window-size=1920,1080'
]
