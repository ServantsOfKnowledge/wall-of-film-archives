"""Hand-picked film archives, cinémathèques, film museums and audiovisual archives for the Wall. Writes data/filmarchives.json.

    python3 tools/filmarchives.py [out]

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city or building level. Event months are the usual month, not this year's dates.
A url of None is filled from Wikidata (P856) by tools/photos.py; a url given here always wins.
Runs in GitHub Actions (world-filmarchives.yml) whenever this file changes, so an edit here is all a new entry needs.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

SHOWS = E('Screenings of classic and restored films', 'season')
READ = E('Library and reading room for researchers', 'open')

A = [
 # South Asia
 ('nfai', 'National Film Archive of India', 'archive', 'Pune', 'India', SA, 18.5167, 73.8296, 1964, None,
  'India’s national film archive on Law College Road, keeper of Raja Harishchandra fragments, Prabhat Studios classics and tens of thousands of reels, posters and scripts. Now part of NFDC.',
  [E('Film appreciation courses, run with FTII', 'volunteer'), READ, SHOWS]),
 ('ftii', 'Film and Television Institute of India', 'institute', 'Pune', 'India', SA, 18.5173, 73.8288, 1960, None,
  'India’s national film school, on the old Prabhat Studios lot, where generations of directors, actors and editors trained.',
  [E('Short film appreciation courses across India', 'volunteer'), E('Student films screened and streamed', 'online')]),
 ('fhf', 'Film Heritage Foundation', 'restoration', 'Mumbai', 'India', SA, 19.1197, 72.8468, 2014, 'https://filmheritagefoundation.co.in',
  'A non-profit started by filmmaker Shivendra Singh Dungarpur to save India’s film heritage: it collects reels, cameras and posters, restores films and trains archivists.',
  [E('Film Preservation and Restoration Workshop India', 'volunteer'), E('Screenings of restored Indian classics', 'season')]),
 ('nmic', 'National Museum of Indian Cinema', 'museum', 'Mumbai', 'India', SA, 18.9696, 72.8100, 2019, None,
  'A museum of Indian cinema in the 19th-century Gulshan Mahal bungalow on Pedder Road and a new glass building beside it, from magic lanterns to the multiplex.',
  [E('Visit the galleries', 'open')]),
 ('srfti', 'Satyajit Ray Film and Television Institute', 'institute', 'Kolkata', 'India', SA, 22.4787, 88.4167, 1995, None,
  'A national film school in east Kolkata named after Satyajit Ray, with a library and archive of his work.',
  [E('Student film screenings', 'season')]),
 ('nandan', 'Nandan, West Bengal Film Centre', 'cinematheque', 'Kolkata', 'India', SA, 22.5420, 88.3445, 1985, None,
  'Kolkata’s public film centre beside Rabindra Sadan, opened by Satyajit Ray, whose logo he designed. Home of the city’s film festival.',
  [E('Kolkata International Film Festival', 'festival', 12), SHOWS]),
 ('ksca', 'Kerala State Chalachitra Academy', 'institute', 'Thiruvananthapuram', 'India', SA, 8.5241, 76.9366, 1998, None,
  'Kerala’s film academy, which keeps a film archive and runs the International Film Festival of Kerala, famous for its packed halls and passionate audiences.',
  [E('International Film Festival of Kerala (IFFK)', 'festival', 12), E('Film society screenings across Kerala', 'season')]),
 ('kca', 'Karnataka Chalanachitra Academy', 'institute', 'Bengaluru', 'India', SA, 12.9716, 77.5946, 2009, None,
  'Karnataka’s film academy in Bengaluru, which collects Kannada films and books on cinema and runs the Bengaluru International Film Festival.',
  [E('Bengaluru International Film Festival (BIFFes)', 'festival'), E('Film appreciation workshops', 'volunteer')]),
 ('suchitra', 'Suchitra Film Society', 'cinematheque', 'Bengaluru', 'India', SA, 12.9270, 77.5650, 1971, None,
  'One of India’s oldest film societies, with its own cinema and arts centre in Banashankari, showing world cinema to members since the 1970s.',
  [E('Weekly screenings of world cinema for members', 'season'), E('Talks, workshops and children’s film shows', 'volunteer')]),
 ('aim', 'Archive of Indian Music', 'av', 'Bengaluru', 'India', SA, 12.9716, 77.5946, 2016, None,
  'A non-profit archive of old Indian gramophone records, digitising 78s and early radio so that voices from a century ago can be heard again.',
  [E('Listen to digitised 78 rpm records online', 'online')]),
 ('pbarchives', 'Prasar Bharati Archives', 'av', 'New Delhi', 'India', SA, 28.6236, 77.2189, None, None,
  'The archive of All India Radio and Doordarshan: decades of speeches, concerts, plays and broadcasts.',
  [E('Archive broadcasts online', 'online')]),
 ('padma', 'Pad.ma', 'archive', 'Online', 'India', SA, 21.8, 79.6, 2008, 'https://pad.ma',
  'Public Access Digital Media Archive: an open online archive of annotated video footage, mostly from South Asia, set up by CAMP (Mumbai), Alternative Law Forum (Bangalore) and 0x2620 (Berlin).',
  [E('Watch and annotate footage', 'online')]),
 ('indiancinema', 'Indiancine.ma', 'archive', 'Online', 'India', SA, 23.0, 79.5, 2013, 'https://indiancine.ma',
  'An open, annotated online archive of Indian cinema from the makers of Pad.ma, launched in Bangalore in 2013 for the cinema centenary: a page for over 60,000 films, and full films to watch once their copyright has run out.',
  [E('Watch out-of-copyright Indian films and annotate them', 'online')]),
 ('bfa', 'Bangladesh Film Archive', 'archive', 'Dhaka', 'Bangladesh', SA, 23.7781, 90.3792, 1978, None,
  'Bangladesh’s national film archive in Agargaon, collecting the country’s films, posters and books, with a cinema and a film museum.',
  [READ, SHOWS]),

 # East and Southeast Asia
 ('nfaj', 'National Film Archive of Japan', 'archive', 'Tokyo', 'Japan', EA, 35.6765, 139.7720, 2018, 'https://www.nfaj.go.jp',
  'Japan’s national film archive in Kyobashi, a separate national institution since 2018 after decades as the film centre of the National Museum of Modern Art.',
  [SHOWS, E('Exhibitions of Japanese film posters and equipment', 'open')]),
 ('kofa', 'Korean Film Archive', 'archive', 'Seoul', 'South Korea', EA, 37.5795, 126.8912, 1974, None,
  'South Korea’s national film archive in Sangam-dong, with a cinema, a film museum and a library.',
  [E('Hundreds of classic Korean films free on its YouTube channel', 'online'), SHOWS, E('Korean Film Museum', 'open')]),
 ('cfa', 'China Film Archive', 'archive', 'Beijing', 'China', EA, 40.0042, 116.4800, 1958, None,
  'China’s national film archive, which also runs an art-house cinema and a film museum in Beijing.',
  [SHOWS]),
 ('hkfa', 'Hong Kong Film Archive', 'archive', 'Hong Kong', 'China', EA, 22.2830, 114.2230, 2001, None,
  'The public film archive in Sai Wan Ho, collecting Hong Kong cinema from Cantonese opera films to kung fu and new wave.',
  [SHOWS, E('Free exhibitions', 'open'), READ]),
 ('tfai', 'Taiwan Film and Audiovisual Institute', 'archive', 'New Taipei', 'Taiwan', EA, 25.0110, 121.4630, 1978, None,
  'Taiwan’s national film archive, holding films, television and sound recordings.',
  [SHOWS, E('Restored Taiwanese classics online', 'online')]),
 ('afa', 'Asian Film Archive', 'archive', 'Singapore', 'Singapore', EA, 1.2981, 103.8489, 2005, 'https://www.asianfilmarchive.org',
  'A non-profit archive of Asian cinema, with its own cinema, the Oldham Theatre, near the National Library.',
  [SHOWS, E('Talks and workshops on film', 'volunteer')]),
 ('tfa', 'Thai Film Archive', 'archive', 'Salaya', 'Thailand', EA, 13.7940, 100.3210, 1984, None,
  'Thailand’s film archive at Salaya, outside Bangkok, with a film museum, a cinema and a library.',
  [E('Film museum', 'open'), SHOWS]),
 ('sinematek', 'Sinematek Indonesia', 'archive', 'Jakarta', 'Indonesia', EA, -6.2008, 106.8307, 1975, None,
  'Southeast Asia’s first film archive, in the Usmar Ismail building in Kuningan.',
  [READ]),
 ('vfi', 'Vietnam Film Institute', 'archive', 'Hanoi', 'Vietnam', EA, 21.0285, 105.8048, 1979, None,
  'Vietnam’s national film archive and research institute.',
  [READ]),

 # Europe
 ('cf', 'La Cinémathèque française', 'cinematheque', 'Paris', 'France', EU, 48.8371, 2.3825, 1936, 'https://www.cinematheque.fr',
  'Henri Langlois’s cinémathèque, where the French New Wave learned cinema, now in Frank Gehry’s building in Bercy with four screens, a museum and a library.',
  [E('Screenings every day', 'season'), E('HENRI: rare films to stream free', 'online'), E('Museum and exhibitions', 'open')]),
 ('lumiere', 'Institut Lumière', 'museum', 'Lyon', 'France', EU, 45.7454, 4.8698, 1982, 'https://www.institut-lumiere.org',
  'A museum and cinema in the Lumière family villa in Monplaisir, beside the street where the Lumière brothers shot their first film.',
  [E('Festival Lumière, a festival of classic films', 'festival', 10), E('Museum of the Cinématographe', 'open'), SHOWS]),
 ('ina', 'Institut national de l’audiovisuel (INA)', 'av', 'Bry-sur-Marne', 'France', EU, 48.8380, 2.5260, 1975, 'https://www.ina.fr',
  'France’s archive of radio and television, which keeps every broadcast made in the country.',
  [E('Free clips on ina.fr', 'online'), E('INA Thèque reading room in Paris', 'open')]),
 ('bfi', 'BFI National Archive and BFI Southbank', 'archive', 'London', 'United Kingdom', EU, 51.5068, -0.1150, 1935, 'https://www.bfi.org.uk',
  'One of the largest film archives in the world, with its vaults in Hertfordshire and its cinemas, library and Mediatheque on London’s South Bank.',
  [E('BFI London Film Festival', 'festival', 10), E('Britain on Film: thousands of archive films free online', 'online'), SHOWS]),
 ('ifi', 'Irish Film Institute', 'archive', 'Dublin', 'Ireland', EU, 53.3445, -6.2650, 1943, None,
  'Ireland’s film archive and cinema in Temple Bar.',
  [E('IFI Player: Irish archive films online', 'online'), SHOWS]),
 ('bologna', 'Cineteca di Bologna', 'archive', 'Bologna', 'Italy', EU, 44.5005, 11.3335, 1962, 'https://www.cinetecadibologna.it',
  'The city film archive whose lab, L’Immagine Ritrovata, restores films from all over the world, and whose festival shows them on the biggest screen in Italy.',
  [E('Il Cinema Ritrovato', 'festival', 6), E('Summer screenings in Piazza Maggiore', 'season', 7)]),
 ('mnc', 'Museo Nazionale del Cinema', 'museum', 'Turin', 'Italy', EU, 45.0690, 7.6932, 1941, 'https://www.museocinema.it',
  'Italy’s cinema museum, inside the Mole Antonelliana, with optical toys, film sets and a glass lift up through the dome.',
  [E('Visit the museum', 'open'), E('Torino Film Festival', 'festival', 11)]),
 ('csc', 'Cineteca Nazionale', 'archive', 'Rome', 'Italy', EU, 41.8560, 12.5700, 1949, None,
  'Italy’s national film archive, part of the Centro Sperimentale di Cinematografia next to Cinecittà.',
  [READ]),
 ('friuli', 'Cineteca del Friuli', 'archive', 'Gemona del Friuli', 'Italy', EU, 46.2750, 13.1390, 1977, None,
  'A film archive in a small town in north-east Italy, co-founder of the world’s great festival of silent film.',
  [E('Le Giornate del Cinema Muto, Pordenone', 'festival', 10)]),
 ('dk', 'Deutsche Kinemathek', 'museum', 'Berlin', 'Germany', EU, 52.5096, 13.3760, 1963, 'https://www.deutsche-kinemathek.de',
  'Germany’s museum and archive of film and television, whose collections include the estate of Marlene Dietrich.',
  [E('Berlinale Retrospective', 'festival', 2), E('Exhibitions and online collections', 'online')]),
 ('dff', 'DFF – Deutsches Filminstitut & Filmmuseum', 'museum', 'Frankfurt', 'Germany', EU, 50.1055, 8.6800, 1949, None,
  'A film museum and archive on Frankfurt’s Museumsufer, with a cinema in the basement.',
  [E('Film museum', 'open'), SHOWS]),
 ('filmmuseum-muc', 'Filmmuseum München', 'cinematheque', 'Munich', 'Germany', EU, 48.1351, 11.5730, 1963, None,
  'A city film museum known for reconstructing damaged and incomplete silent films.',
  [SHOWS]),
 ('ofm', 'Österreichisches Filmmuseum', 'cinematheque', 'Vienna', 'Austria', EU, 48.2048, 16.3689, 1964, 'https://www.filmmuseum.at',
  'Vienna’s film museum in the Albertina building, a cinema that shows films only in their original form.',
  [SHOWS]),
 ('suisse', 'Cinémathèque suisse', 'cinematheque', 'Lausanne', 'Switzerland', EU, 46.5197, 6.6323, 1948, None,
  'Switzerland’s national film archive, with cinemas in Lausanne and a research centre in Penthaz.',
  [SHOWS]),
 ('eye', 'Eye Filmmuseum', 'museum', 'Amsterdam', 'Netherlands', EU, 52.3843, 4.9010, 1946, 'https://www.eyefilm.nl',
  'The Dutch film museum, in a white building on the IJ across from Amsterdam Centraal.',
  [E('Exhibitions', 'open'), SHOWS]),
 ('beeld', 'Netherlands Institute for Sound & Vision', 'av', 'Hilversum', 'Netherlands', EU, 52.2370, 5.1700, 1997, None,
  'The Dutch archive of radio and television, in a building whose coloured glass walls are printed with images from TV history.',
  [E('Open Images: archive films free to reuse', 'online'), E('Museum of broadcasting', 'open')]),
 ('cinematek', 'Cinémathèque royale de Belgique (CINEMATEK)', 'cinematheque', 'Brussels', 'Belgium', EU, 50.8433, 4.3610, 1938, None,
  'Belgium’s royal film archive, in the Palais des Beaux-Arts, whose silent films are shown with a live pianist.',
  [E('Silent films with live piano', 'season'), SHOWS]),
 ('filmoteca-es', 'Filmoteca Española', 'archive', 'Madrid', 'Spain', EU, 40.4120, -3.6990, 1953, None,
  'Spain’s national film archive, which screens its films in the Cine Doré in Lavapiés.',
  [SHOWS]),
 ('filmoteca-cat', 'Filmoteca de Catalunya', 'cinematheque', 'Barcelona', 'Spain', EU, 41.3790, 2.1700, 1981, None,
  'Catalonia’s film archive, with cinemas and a library in the Raval.',
  [SHOWS, READ]),
 ('cinemateca-pt', 'Cinemateca Portuguesa', 'cinematheque', 'Lisbon', 'Portugal', EU, 38.7200, -9.1480, 1948, None,
  'Portugal’s film museum on Rua Barata Salgueiro, with its archive centre (ANIM) outside Lisbon.',
  [SHOWS]),
 ('sfi', 'Swedish Film Institute', 'archive', 'Stockholm', 'Sweden', EU, 59.3400, 18.0880, 1963, None,
  'Sweden’s film institute and archive in the Filmhuset building, home of the Cinemateket screenings.',
  [SHOWS, E('Filmarkivet: Swedish archive films free online', 'online')]),
 ('dfi', 'Danish Film Institute', 'archive', 'Copenhagen', 'Denmark', EU, 55.6830, 12.5750, 1941, None,
  'Denmark’s film institute, with the Cinemateket cinemas and library on Gothersgade.',
  [SHOWS, E('Danish archive films free online', 'online')]),
 ('nfa-cz', 'Národní filmový archiv', 'archive', 'Prague', 'Czechia', EU, 50.0900, 14.4500, 1943, None,
  'The Czech national film archive, one of the oldest in Europe, which runs the Ponrepo cinema.',
  [SHOWS]),
 ('fina', 'Filmoteka Narodowa – Instytut Audiowizualny', 'archive', 'Warsaw', 'Poland', EU, 52.2297, 21.0122, 1955, None,
  'Poland’s national film and audiovisual archive, which runs the Iluzjon cinema.',
  [SHOWS, E('Ninateka: Polish films and broadcasts online', 'online')]),
 ('tainiothiki', 'Greek Film Archive', 'cinematheque', 'Athens', 'Greece', EU, 37.9770, 23.7110, 1963, None,
  'Greece’s film archive, with cinemas and an outdoor summer screen in Kerameikos.',
  [E('Open-air summer cinema', 'season', 7)]),
 ('gosfilmofond', 'Gosfilmofond', 'archive', 'Belye Stolby', 'Russia', EU, 55.3330, 37.8500, 1948, None,
  'Russia’s state film archive, outside Moscow, one of the largest in the world.',
  [E('Belye Stolby festival of archive films', 'festival', 2)]),

 # North America
 ('packard', 'Library of Congress Packard Campus', 'av', 'Culpeper', 'United States', NA, 38.4373, -77.9862, 2007, None,
  'The Library of Congress keeps its films, television and sound recordings here, in a former Cold War bunker dug into a Virginia hill.',
  [E('National Screening Room: films free online', 'online'), E('Free screenings in the campus theatre', 'season')]),
 ('moma', 'MoMA Department of Film', 'museum', 'New York', 'United States', NA, 40.7614, -73.9776, 1935, None,
  'The film collection of the Museum of Modern Art, one of the first museums to treat film as art.',
  [E('To Save and Project: festival of film preservation', 'festival', 1), SHOWS]),
 ('anthology', 'Anthology Film Archives', 'cinematheque', 'New York', 'United States', NA, 40.7245, -73.9900, 1970, 'https://anthologyfilmarchives.org',
  'A home for experimental and independent film in the East Village, in an old courthouse.',
  [E('Essential Cinema Repertory', 'season'), SHOWS]),
 ('eastman', 'George Eastman Museum', 'museum', 'Rochester', 'United States', NA, 43.1526, -77.5800, 1947, 'https://www.eastman.org',
  'A museum of photography and film in George Eastman’s mansion, with a film archive and a school of film preservation.',
  [E('The Nitrate Picture Show, a festival of nitrate prints', 'festival'), E('Dryden Theatre screenings', 'season')]),
 ('ucla', 'UCLA Film & Television Archive', 'archive', 'Los Angeles', 'United States', NA, 34.0596, -118.4460, 1965, None,
  'One of the largest film and television archives in the United States, with the Billy Wilder Theater in Westwood.',
  [E('UCLA Festival of Preservation', 'festival'), SHOWS]),
 ('academy', 'Academy Museum of Motion Pictures', 'museum', 'Los Angeles', 'United States', NA, 34.0631, -118.3589, 2021, 'https://www.academymuseum.org',
  'The film museum of the Academy of Motion Picture Arts and Sciences, in the old May Company building on Wilshire Boulevard and a glass sphere beside it.',
  [E('Visit the museum', 'open'), SHOWS]),
 ('hfa', 'Harvard Film Archive', 'cinematheque', 'Cambridge', 'United States', NA, 42.3720, -71.1140, 1979, None,
  'A cinémathèque in Le Corbusier’s Carpenter Center, showing films from Harvard’s collection.',
  [SHOWS]),
 ('cq', 'Cinémathèque québécoise', 'cinematheque', 'Montreal', 'Canada', NA, 45.5150, -73.5630, 1963, None,
  'Quebec’s film museum and archive in the Latin Quarter, with a strong animation collection.',
  [SHOWS, E('Exhibitions', 'open')]),

 # Latin America
 ('cineteca-mx', 'Cineteca Nacional', 'cinematheque', 'Mexico City', 'Mexico', LA, 19.3600, -99.1640, 1974, None,
  'Mexico’s national cinémathèque in Coyoacán, with many screens and a garden.',
  [E('International Film Showcase (Muestra), twice a year', 'festival'), SHOWS]),
 ('unam', 'Filmoteca UNAM', 'archive', 'Mexico City', 'Mexico', LA, 19.3140, -99.1860, 1960, None,
  'The film archive of Mexico’s national university, one of the largest in Latin America.',
  [SHOWS]),
 ('cinemateca-br', 'Cinemateca Brasileira', 'archive', 'São Paulo', 'Brazil', LA, -23.5910, -46.6560, 1946, None,
  'Brazil’s national film archive, in an old slaughterhouse in Vila Clementino.',
  [SHOWS]),
 ('ducros', 'Museo del Cine Pablo Ducrós Hicken', 'museum', 'Buenos Aires', 'Argentina', LA, -34.6280, -58.3640, 1971, None,
  'Buenos Aires’s city film museum in La Boca, keeper of early Argentine cinema.',
  [E('Visit the museum', 'open')]),
 ('cinemateca-cu', 'Cinemateca de Cuba', 'cinematheque', 'Havana', 'Cuba', LA, 23.1390, -82.3820, 1960, None,
  'The film archive of Cuba’s film institute (ICAIC), which screens at the Cine 23 y 12.',
  [E('Festival of New Latin American Cinema', 'festival', 12)]),

 # Africa and the Middle East
 ('ouaga', 'Cinémathèque africaine de Ouagadougou', 'cinematheque', 'Ouagadougou', 'Burkina Faso', AF, 12.3714, -1.5197, 1989, None,
  'The film archive of FESPACO, Africa’s largest film festival, keeping African films that could be lost.',
  [E('FESPACO, every two years', 'festival', 2)]),
 ('tanger', 'Cinémathèque de Tanger', 'cinematheque', 'Tangier', 'Morocco', AF, 35.7820, -5.8130, 2007, None,
  'An independent cinémathèque in the 1938 Cinema Rif on Grand Socco, with a café and an archive of Arab and African film.',
  [SHOWS]),
 ('nfvsa', 'National Film, Video and Sound Archives', 'av', 'Pretoria', 'South Africa', AF, -25.7461, 28.1881, 1964, None,
  'South Africa’s national archive of film, video and sound.',
  [READ]),
 ('nfc-ng', 'Nigerian Film Corporation', 'archive', 'Jos', 'Nigeria', AF, 9.8965, 8.8583, 1979, None,
  'Nigeria’s film corporation, which runs the National Film Institute and the national film archive.',
  [READ]),
 ('jlem', 'Jerusalem Cinematheque', 'cinematheque', 'Jerusalem', 'Israel', AF, 31.7700, 35.2280, 1973, None,
  'A cinémathèque and film archive above the Hinnom Valley.',
  [E('Jerusalem Film Festival', 'festival', 7), SHOWS]),
 ('nfa-ir', 'National Film Archive of Iran', 'archive', 'Tehran', 'Iran', AF, 35.6892, 51.3890, 1949, None,
  'Iran’s national film archive.',
  [READ]),

 # Oceania
 ('nfsa', 'National Film and Sound Archive', 'av', 'Canberra', 'Australia', OC, -35.2834, 149.1214, 1984, 'https://www.nfsa.gov.au',
  'Australia’s audiovisual archive, in an art deco building in Acton that was once the Institute of Anatomy.',
  [E('Arc cinema screenings', 'season'), E('Collection online', 'online')]),
 ('acmi', 'ACMI', 'museum', 'Melbourne', 'Australia', OC, -37.8176, 144.9690, 2002, 'https://www.acmi.net.au',
  'Australia’s museum of screen culture at Federation Square, free to enter.',
  [E('The Story of the Moving Image, a free exhibition', 'open'), SHOWS]),
 ('ngataonga', 'Ngā Taonga Sound & Vision', 'av', 'Wellington', 'New Zealand', OC, -41.2865, 174.7762, 2014, None,
  'New Zealand’s archive of film, television and radio.',
  [E('Collection online', 'online')]),
]

# Run by a government or public body; everything else is private (trusts, foundations, societies, universities, non-profits).
GOV = {'nfai', 'ftii', 'nmic', 'srfti', 'nandan', 'ksca', 'kca', 'pbarchives', 'bfa', 'nfaj', 'kofa', 'cfa', 'hkfa', 'tfai', 'tfa', 'sinematek', 'vfi',
       'ina', 'csc', 'filmmuseum-muc', 'beeld', 'filmoteca-es', 'filmoteca-cat', 'cinemateca-pt', 'sfi', 'dfi', 'nfa-cz', 'fina', 'gosfilmofond',
       'packard', 'cineteca-mx', 'cinemateca-br', 'ducros', 'cinemateca-cu', 'ouaga', 'nfvsa', 'nfc-ng', 'nfa-ir', 'nfsa', 'acmi'}

# One thing to look out for at each archive.
# Online-only archives: their map point is just the middle of the country.
APPROX = {'padma': 'country', 'indiancinema': 'country'}

TREASURE = {
    'padma': 'Hours of raw, uncut footage from South Asia, searchable by what is said in it.',
    'indiancinema': 'Every Indian film it knows gets its own page, and old films play in full, with notes anyone can add.',
    'nfai': 'Surviving reels of Raja Harishchandra (1913), the first Indian feature film.',
    'ftii': 'The Wisdom Tree on campus, where students have argued about films for decades.',
    'fhf': 'Old cameras, projectors and lobby cards rescued from closed studios and single screens.',
    'nmic': 'Gulshan Mahal, the heritage bungalow that holds the story of Indian cinema.',
    'nandan': 'The Nandan logo, drawn by Satyajit Ray himself.',
    'ksca': 'Queues around the block at the IFFK, Kerala’s film festival, where every screening is full.',
    'aim': 'The crackle of 78 rpm records of singers who were never filmed.',
    'nfaj': 'Momijigari (1899), the oldest surviving Japanese film, an Important Cultural Property.',
    'hkfa': 'Cantonese opera films from the 1950s, when Hong Kong made hundreds a year.',
    'cf': 'Georges Méliès’s automata and drawings in the museum.',
    'lumiere': 'The hangar on Rue du Premier-Film, where the Lumière brothers filmed workers leaving their factory in 1895.',
    'bfi': 'The Mediatheque, where you can watch archive films and TV for free.',
    'bologna': 'Thousands watching a restored classic under the stars in Piazza Maggiore.',
    'mnc': 'Lying back in red chaise longues in the Temple Hall under the dome.',
    'friuli': 'Silent films with live orchestras, in a festival that draws archivists from all over the world.',
    'dk': 'Marlene Dietrich’s costumes and letters.',
    'eye': 'The free ferry across the IJ from Centraal Station to the building.',
    'beeld': 'The glass walls printed with stills from Dutch television.',
    'cinematek': 'A pianist playing live to the silent films, as in 1920.',
    'filmoteca-es': 'The Cine Doré, a 1923 cinema saved from demolition.',
    'packard': 'Vaults kept cold for nitrate film, inside a hill built to survive a nuclear war.',
    'eastman': 'The Dryden Theatre, one of the few cinemas still allowed to project nitrate film.',
    'academy': 'Bruce, the last surviving full-size shark cast from Jaws, hanging over the escalators.',
    'hfa': 'Le Corbusier’s only building in North America.',
    'tanger': 'The café of Cinema Rif, looking out on the Grand Socco.',
    'nfsa': 'Australian animals carved into the art deco building.',
    'acmi': 'Early optical toys and the cameras that came after them, in the free exhibition.',
}

# Days observed by film archives everywhere.
DAYS = [
 E('World Day for Audiovisual Heritage (27 October)', 'day', 10, None, 'https://www.unesco.org/en/days/audiovisual-heritage'),
 E('Home Movie Day: bring your family films to be checked and shown', 'day', 10),
 E('European Heritage Days: archives open their vaults', 'day', 9),
]

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    assert not (set(APPROX) - set(ids)), set(APPROX) - set(ids)
    kinds = {'archive', 'cinematheque', 'museum', 'av', 'restoration', 'institute'}
    for r in rows:
        assert r['kind'] in kinds, r['id']
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert -90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180, r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'filmarchives': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'archives', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/filmarchives.json')
