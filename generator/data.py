"""All facts used on the site. Every item traces to notes.md."""
NAME='Prime Care Dental'
LEGAL='Prime Care Dental Center, P.A.'
GNAME='Prime Care Dental - Dr. Mary Rose Alon-Alon & Dr. Claire Alon-Alon Sayoc'
PHONE='(904) 215-2199'; TEL='tel:+19042152199'; FAX='(904) 215-2188'
EMAIL='primecaredds@gmail.com'   # from their Nextdoor page — flagged unconfirmed
ST='1555 Kingsley Ave, Suite 306'; CITY='Orange Park'; REGION='FL'; ZIP='32073'
ADDR=f'{ST}, {CITY}, {REGION} {ZIP}'
PLAZA='Kingsley Bellair Crossing'
LAT=30.1661227; LNG=-81.7288632
GMAPS='https://www.google.com/maps/place/Prime+Care+Dental+-+Dr.+Mary+Rose+Alon-Alon+%26+Dr.+Claire+Alon-Alon+Sayoc/@30.1661227,-81.7288632,17z/data=!4m6!3m5!1s0x88e5c5d17f24a9c9:0xa7e725e75542656d!8m2!3d30.1661227!4d-81.7288632'
DIR='https://www.google.com/maps/dir/?api=1&destination=Prime+Care+Dental%2C+1555+Kingsley+Ave+Ste+306%2C+Orange+Park%2C+FL+32073'
GBP_CID='12098680599452214637'   # = 0xa7e725e75542656d from the resolved place URL
GBP=f'https://www.google.com/maps?cid={GBP_CID}'
GBP_SHORT='https://maps.app.goo.gl/o13nna44fkwyPAoj7'
MAPEMBED=f'https://maps.google.com/maps?cid={GBP_CID}&z=17&output=embed'   # embeds the same GBP place card
NEXTDOOR='https://nextdoor.com/pages/prime-care-dental-orange-park-fl/'
OLDSITE='http://www.primecaredentalorangepark.com/'
CARECREDIT='https://www.carecredit.com/'
RATING=4.4; NREV=94
# Google hours (old site says Thu until 5 PM; Nextdoor says 8:45–5 Mon–Thu → Google wins, flagged)
HOURS=[('Monday','08:30','17:00'),('Tuesday','08:30','17:00'),('Wednesday','08:30','17:00'),('Thursday','08:30','12:00'),('Friday',None,None),('Saturday',None,None),('Sunday',None,None)]
DOCTORS=[
 dict(id='dr-mary-rose',name='Dr. Mary Rose Alon-Alon',cred='D.D.S.',short='Dr. Mary Rose',mono='MR',
      facts=[('General practice dentist','NPPES NPI registry'),('Florida dental license DN 14708','NPPES NPI registry'),('President, Prime Care Dental Center, P.A.','Florida Division of Corporations')]),
 dict(id='dr-claire',name='Dr. Claire Alon-Alon Sayoc',cred='D.M.D.',short='Dr. Claire',mono='C',
      facts=[('General practice dentist (listed as Angela Claire Sayoc, DMD)','NPPES NPI registry'),('Florida dental license DN 24676','NPPES NPI registry'),('Vice President, Prime Care Dental Center, P.A.','Florida Division of Corporations')]),
]
# services: exactly the list on their own homepage
SERVICES=[
 ('cleanings','Cleanings & Exams','A1','Routine cleanings and thorough exams: their site describes checking the overall health of teeth and gums, oral cancer exams, and x-rays when necessary.'),
 ('fillings','Tooth-Colored Fillings','A2','Fillings that match the shade of your natural tooth, listed on their site as one of their core services.'),
 ('crowns','Porcelain Crowns','B1','Porcelain crowns (caps) cover and protect a weakened or damaged tooth.'),
 ('veneers','Porcelain Veneers','B2','Thin porcelain veneers are part of the cosmetic side of the practice, which signs itself "General & Cosmetic Dentistry."'),
 ('implants','Dental Implants','C1','Dental implants are on the practice\'s own list of services. Call to talk through whether they fit your situation.'),
 ('dentures','Dentures & Partials','C2','Full dentures and partial dentures, both listed on their site.'),
 ('whitening','Teeth Whitening','D2','Teeth whitening, listed with their cosmetic services.'),
 ('emergencies','Dental Emergencies','D3','From their site: "Should a dental emergency occur, we make every effort to see and care for you as soon as possible." Call the office first.'),
]
PRINCIPLES=[
 ('Prevention first','They describe their approach as "dental health care" vs. "disease care": thorough exams, oral cancer exams, and x-rays when necessary.'),
 ('Uncompromising safety','Sterilization and cross-contamination processes using standards recommended by the ADA, OSHA and the CDC.'),
 ('Keeps learning','The team says it attends dental lectures, meetings and conventions to keep up with new techniques and equipment.'),
 ('A calmer visit','"We understand how uneasy some patients may feel about their dental visits." Their stated goal is a relaxing, positive experience.'),
]
PAYMENT=['Cash','Personal checks','Money orders','Most major credit cards','CareCredit financing']
ACCESS=['Wheelchair-accessible entrance','Wheelchair-accessible parking lot','Wheelchair-accessible restroom']
TOPICS=[('kind dentists',4),('smile makeover',2),('anxiety-free visit',2),('family feel',2),('family-friendly',2)]
