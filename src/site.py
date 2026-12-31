import base64,pathlib,json,re
R=pathlib.Path(__file__).parent; I=R/'img'
def uri(n):
    t={'png':'png','jpg':'jpeg','jpeg':'jpeg'}.get(n.rsplit('.',1)[-1],'webp')
    return f'data:image/{t};base64,'+base64.b64encode((I/n).read_bytes()).decode()
LOGO,MOTO='logo-new.png','moto.jpg'
P45='IMG_3208.jpeg'; E91='IMG_20250121_155513_edit_113903127779049-1-scaled.jpg'; VOL='photo-1527593167147-e9c94a5883e6'
def img(n,alt,cls=''): return f'<img data-i="{n}" alt="{alt}" class="{cls}">'
fonts=''
for fam,pkg,w in [('Barlow Condensed','barlow-condensed',800),('Barlow Condensed','barlow-condensed',600),('Poppins','poppins',400),('Poppins','poppins',600)]:
    b=base64.b64encode((R/f'node_modules/@fontsource/{pkg}/files/{pkg}-latin-{w}-normal.woff2').read_bytes()).decode()
    fonts+=f'@font-face{{font-family:"{fam}";font-weight:{w};src:url(data:font/woff2;base64,{b}) format("woff2")}}'

def txt(k):
    h=(R/'contenu'/f'{k}.html').read_text()
    h=re.sub(r'<p></p>\n?|<(p|h2)>(Step \d|Télécharger|Découvrez nos formules|Cliquez-ici[^<]*)</\1>\n?','',h)
    return re.sub(r'^<h2>.*?</h2>\n?','',h)
DETAIL={'permis-b':('Permis B voiture','formations'),'aac':('Conduite accompagnée (AAC)','formations'),'supervisee':('Conduite supervisée','formations'),'permis-moto':('Permis moto A2 et A','formations'),'passerelle':('Passerelle boîte automatique vers manuelle','formations'),'code':('Code de la route','formations'),'post-permis':('Formation post-permis','formations'),'evaluation':('Évaluation de départ','formations'),'lecons':('Leçons de conduite','formations'),'parcours':('Parcours de formation','formations'),'enjeux':('Les enjeux de la formation','formations'),'charte':('La charte','regles'),'reglement-interieur':('Règlement intérieur','regles'),'mentions':('Mentions légales','label'),'confidentialite':('Politique de confidentialité','label')}
def detail(k):
    t,back=DETAIL[k]
    acts=f'<p class="acts">{btn("#/inscription","S’inscrire","white")}</p>' if back=='formations' else ''
    return head('',t,'COCO Auto-école, Étampes et Pithiviers.',acts)+sec(f'<div class="prose">{txt(k)}</div><p>{btn("#/"+back,"Retour","line")}</p>')
def more(k): return f'<p>{btn("#/"+k,"En détail","line")}</p>'
def old(rows,t,col): return table(t,col,rows)

TODO=lambda t:f'<span class="todo">À compléter : {t}</span>'
def head(k,title,text,extra=''): return f'<div class="phead"><div class="wrap"><h1>{title}</h1><p>{text}</p>{extra}</div></div>'
def btn(h,t,c=''): return f'<a class="btn {c}" href="{h}">{t}</a>'
def cards(items,c='g3'): return f'<div class="{c}">'+''.join(f'<article class="card"><h3>{a}</h3>{b}</article>' for a,b in items)+'</div>'
def sec(body,c=''): return f'<section class="{c}"><div class="wrap">{body}</div></section>'

def formula(n,box,price,items,col,new=False,pop=''):
    li=''.join(f'<li>{x}</li>' for x in items)
    tag='<span class="tag">Nouvelle formule</span>' if new else ''
    return f'<article class="f" style="--c:var(--{col})"><header><h3>{n}</h3><span>{box}</span></header><div><p class="price">{price}<small> TTC</small></p>{tag}<ul>{li}</ul><p class="acts">{btn("#/rdv","Prendre RDV","solid")}{btn("#/financement","En savoir plus","line")}</p></div></article>'
def coco(n,h,price,seances,col,box='Manuelle ou automatique',new=False):
    les=f'{h} leçons de conduite'+(' en boîte automatique' if n=='COCO 13' else '')+' (45 à 55 min)'
    return formula(n,box,price,["Livret d’apprentissage",les,f'{seances} séances d’écoute pédagogique offertes','Accompagnement à l’examen pratique'],col,new)
def aac(h,price,col,new=False):
    return formula(f'AAC / CS {h} h','Manuelle ou automatique',price,["Livret d’apprentissage",f'{h} leçons de conduite','1 rendez-vous préalable','2 rendez-vous pédagogiques AAC','1 rendez-vous pédagogique CS','Accompagnement à l’examen pratique'],col,new)
def moto(n,price,d,col):
    return formula(f'A1 / A2, {n} leçons','Moto',price,[f'{n} leçons de conduite',d,'Accompagnement à l’examen (plateau et circulation)','Livret d’apprentissage numérique'],col)

voiture=coco('COCO 13',13,'900 €',2,'green','Boîte automatique',True)+coco('COCO 20',20,'1 130 €',2,'pink')+coco('COCO 25',25,'1 415 €',4,'violet')+coco('COCO 30',30,'1 655 €',6,'pink')+coco('COCO 35',35,'1 865 €',6,'green')
accomp=aac(20,'1 465 €','blue')+aac(25,'1 765 €','pink',True)
motos=moto(20,'985 €','dont 12 hors circulation et 8 en circulation','pink')+moto(30,'1 395 €','dont 18 hors circulation et 12 en circulation','violet')+formula('Passerelle A','Moto','395 €',['Passerelle moto vers le permis A'],'green')
def tabs(i):
    return f'''<div class="tabs" role="group" aria-label="Type de formation">
<button aria-pressed="true" data-t="{i}v">Voiture</button><button aria-pressed="false" data-t="{i}a">AAC et supervisée</button><button aria-pressed="false" data-t="{i}m">Moto</button></div>
<div class="fgrid" id="{i}v">{voiture}</div><div class="fgrid" id="{i}a" hidden>{accomp}</div><div class="fgrid" id="{i}m" hidden>{motos}</div>
<p class="note">Tarifs de l’agence d’Étampes, valables au 05/01/2027. Non inclus dans les formules : frais d’inscription et de dossier 125 €, évaluation de départ 60 €, fabrication du permis 30 €. {TODO("tarifs 2027 de Pithiviers")}</p>'''

def table(t,col,rows): return f'<table style="--c:var(--{col})"><caption>{t}</caption>'+''.join(f'<tr><th scope="row">{a}</th><td>{b} €</td></tr>' for a,b in rows)+'</table>'
unit=(table('Inscription et démarches','pink',[('Frais d’inscription, gestion de dossier',125),('Enregistrement ANTS (demande NEPH)',20),('E-photos agréées ANTS',10),('Demande de fabrication du permis',30),('Renouvellement de contrat périmé, prolongation de 1 an',205),('Changement de formule',50)])
+table('Conduite voiture','blue',[('Leçon de conduite (manuelle ou automatique)',65),('Leçon d’écoute pédagogique (offerte dans les formules)',30),('Leçon de vérification',20),('Évaluation de départ',60),('Accompagnement à l’examen',65),('Manuel de vérification',30),('Livret d’apprentissage numérique',25),('Rendez-vous préalable AAC / CS (2 h)',130),('Rendez-vous pédagogique (2 h théorie + 1 h pratique)',150),('Passerelle voiture, levée du code 78',395)])
+table('Conduite moto','green',[('Leçon de conduite moto (permis A)',65),('Passerelle moto, permis A',395),('Accompagnement examen, hors circulation',65),('Accompagnement examen, en circulation',65),('Livret d’apprentissage numérique',25)])
+table('Code de la route','violet',[('Présentation à l’examen du code (ETG)',30),('Forfait en ligne + accès salle de code (6 mois)',150),('Accès salle de code (6 mois)',50),('Pack web prépa code (1 mois)',20),('Pack web prépa code (3 mois)',50),('Livre de code',20),('Stage de code 3 jours',280),('Stage de code accéléré (7 jours + examen)',330)]))

CREDIT='<p class="credit"><strong>Un crédit vous engage et doit être remboursé. Vérifiez vos capacités de remboursement avant de vous engager.</strong></p>'
def ico(d): return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
def grand(n,u,t,d,c): return f'<article class="fin grand {c}"><p class="gros">{n}<small>{u}</small></p><h3>{t}</h3><p>{d}</p></article>'
def petit(i,t,d,c): return f'<article class="fin petit" style="--c:var(--{c})"><span>{ico(i)}</span><h3>{t}</h3><p>{d}</p></article>'
finance=('<div class="finances">'
+grand('3×','sans frais','Payer en 3 fois','Étalez le règlement de votre formation en trois fois, sans frais.','rose')
+grand('1 €','par jour','Permis à 1 € par jour','Un prêt à taux zéro pour financer votre formation, proposé dans les deux agences.','bleu')
+petit('M2 9l10-5 10 5-10 5zM6 11v5c3 3 9 3 12 0v-5','Mon Compte Formation (CPF)','Utilisez vos droits à la formation pour le permis.<br><a href="https://www.moncompteformation.gouv.fr/">Voir le catalogue CPF →</a>','blue')
+petit('M12 21s-7-6-7-11a7 7 0 0114 0c0 5-7 11-7 11zM9.500 10a2.500 2.500 0 105 0a2.500 2.500 0 10-5 0','Mission locale','Un accompagnement financier possible, dans les deux agences.','green')
+petit('M3 6h18v12H3zM3 10h18M7 15h4','Chèque Région Île-de-France','Pour les élèves franciliens de l’agence d’Étampes, sous conditions.','pink')
+'</div>')+CREDIT

steps='<ol class="steps">'+''.join(f'<li style="--c:var(--{c})"><h3>{a}</h3><p>{b}</p></li>' for a,b,c in [('Inscrivez-vous','Choisissez votre agence et votre formule. Nous pouvons faire votre demande de NEPH.','pink'),('Passez le code','En salle ou en ligne, avec un stage si vous voulez aller vite.','violet'),('Prenez la route','Évaluation de départ, puis leçons avec des moniteurs diplômés.','blue'),('Obtenez le permis','Nous vous accompagnons à l’examen pratique.','green')])+'</ol>'

AVIS=[('Irem D','<p>« Très bonne auto école les moniteurs sont super bien veillant et l’accueil est très chaleureux !!! J’ai obtenu mon permis de conduire grâce à eux ! »</p>'),('Lola D','<p>« Très bonne auto école, moniteur toujours à l’écoute de son élève ! Et la secrétaire fait en sorte de fixer les heures de conduite correctement selon nôtre planning ! »</p>'),('Adrien P','<p>« Très bonne écoute de la part de l’équipe, qui a su s’adapter à mes disponibilités et à mes besoins.. »</p>'),('Nolan T','<p>« Merci pour tout vous m’avez apporté beaucoup et je suis très content d’avoir appris à conduire avec de si bonnes personnes ct agréable et je vous en remercie »</p>')]

def avis(hide=''):
    cols=['pink','violet','blue','green']
    return ''.join(f'<figure class="avis" style="--c:var(--{cols[i]})" {hide}><blockquote>{q[3:-4].strip("«» ")}</blockquote><figcaption><span aria-hidden="true">{n[0]}</span>{n}</figcaption></figure>' for i,(n,q) in enumerate(AVIS))
quotes=f'<div class="defile" tabindex="0" aria-label="Avis des élèves"><div class="piste">{avis()}{avis("aria-hidden=true")}</div></div>'

def rate(where): return f'<div class="rate"><p class="big">&ndash;&nbsp;%</p><div><h3>Taux de réussite {where}</h3><p>{TODO("taux, année et nombre de candidats")}</p><p><a href="https://autoecoles.securite-routiere.gouv.fr/">Comparer sur le site officiel de la Sécurité routière</a></p></div></div>'

def agence(k,name,ph,addr,tel,mail,hours,text,extra):
    h=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in hours)
    return head('',f'Auto-école à {name}',text,f'<p class="acts">{btn("tel:"+tel.replace(" ",""),"Appeler le "+tel,"solid")}{btn("#/inscription","S’inscrire","white")}</p>')+sec(f'''<div class="split">{img(ph,"Vitrine de l’agence de "+name,"ph")}<div><h2>Nous trouver</h2><p>{addr}<br><a href="mailto:{mail}">{mail}</a></p><p>{btn("https://www.google.com/maps/search/?api=1&query="+("Coco+auto+ecole+"+name),"Itinéraire","line")}</p><table class="hours"><caption>Accueil et code</caption>{h}</table></div></div>''')+extra+sec(rate("à "+name),'tint')

et=agence('e','Étampes',E91,'28 rue Paul Doumer, 91150 Étampes','09 84 18 76 14','cocoautoecole.etampes91@gmail.com',[('Mardi et jeudi','10h à 12h et 15h à 19h'),('Mercredi','15h à 18h, permanence téléphonique'),('Vendredi','16h à 20h'),('Samedi','10h à 13h et 14h à 18h, sur rendez-vous')],'Voiture et moto, à deux pas du centre d’examen, avec une alternance de conduite en ville et à la campagne.',
 sec('<h2>Sur la route</h2><p>Leçons de conduite du lundi au samedi, de 8h à 20h. Piste moto à 20 km de l’agence, soit environ 25 minutes.</p><p>Agrément E2309100080. SIRET 949 407 381 00027.</p>'+f'<p>{btn("#/tarifs","Voir les formules et tarifs 2027","solid")}</p>'))
pi=agence('p','Pithiviers',P45,'9 bis Mail Ouest, 45300 Pithiviers','02 38 34 51 15','cocoautoecole45@gmail.com',[('Mardi, jeudi, vendredi','10h à 12h et 15h à 19h'),('Mercredi','15h à 18h'),('Samedi','10h à 14h')],'Une conduite plus urbaine, une formation axée sur la sécurité et un centre d’examen tout proche.',
 sec('<h2>Sur la route</h2><p>Conduite voiture : lundi au vendredi de 8h à 12h et de 13h à 20h, samedi de 8h à 12h et de 13h à 18h. Moto : jeudi et vendredi de 10h à 12h et de 14h à 16h, piste à 6 km.</p><h3>Le simulateur de conduite</h3><p>Familiarisez-vous avec les commandes et entraînez-vous aux situations difficiles (intempéries, freinage d’urgence, démarrage en côte) avant de prendre le volant.</p><p>Agrément E 2004500050. SIRET 88470854600020.</p>'))

PT='<h2>Tarifs publiés sur le site actuel</h2><p>'+TODO("confirmer que ces tarifs s’appliquent à Pithiviers et donner ceux de 2027")+'</p><div class="tables">'+table('Formules voiture','pink',[('15 h, boîte automatique','930'),('20 h, boîte manuelle','1 075'),('25 h','1 375'),('30 h','1 575'),('35 h','1 775'),('Accélérée 16 h (sous conditions)','1 790'),('Accélérée 20 h','1 990'),('Conduite AAC / CS','1 395')])+table('Moto','violet',[('Permis AM','350'),('A1 / A2, 20 heures','940'),('A1 / A2, 30 heures','1 340'),('Passerelle A2 vers A','395')])+table('Prestations','blue',[('Frais d’inscription',120),('Évaluation de départ',55),('Leçon de conduite A et B',62),('Accompagnement à l’examen',62),('Leçon sur simulateur',35),('Code en ligne et en salle, 6 mois',150),('Demande de fabrication du permis',25)])+'</div>'
pi=pi+sec(PT,'tint')

def field(l,t='text',req=True,extra=''): return f'<label>{l}<input type="{t}" {"required" if req else ""} {extra}></label>'
AG='<label>Agence<select><option>Étampes</option><option>Pithiviers</option></select></label>'
OK='<label class="chk"><input type="checkbox" required> J’accepte que COCO Auto-école utilise ces informations pour me recontacter.</label>'
def form(inner,label,cls=''): return f'<form class="{cls}" data-mock>{inner}{OK}<button class="btn solid">{label}</button><p role="status"></p></form>'

def radio(q,n): return f'<fieldset><legend>{q}</legend><label class="chk"><input type="radio" name="{n}" value="oui" required> Oui</label><label class="chk"><input type="radio" name="{n}" value="non"> Non</label></fieldset>'
inscription=head('','Je m’inscris','Quelques informations et vos documents, nous reprenons contact avec vous.')+sec(form(AG+field('Nom et prénom')+field('Adresse mail','email')+field('Numéro de téléphone','tel')+radio('Avez-vous déjà un numéro NEPH ?','neph')+'<div id="nephq" hidden>'+radio('Souhaitez-vous que nous fassions la demande ?','nephd').replace(' required','')+'</div>'+field('Carte d’identité, recto','file')+field('Carte d’identité, verso','file')+field('Facture des frais d’inscription','file',False),'Envoyer mon inscription','narrow'))

rdv=head('','Prendre rendez-vous','En agence ou en visioconférence, pour un renseignement, le code ou une inscription.')+sec(form(AG+'<label>Format<select><option>En agence</option><option>En visioconférence</option><option>Par téléphone</option></select></label><label>Motif<select><option>Renseignements</option><option>Code de la route</option><option>Inscription</option><option>Financement</option></select></label>'+field('Nom et prénom')+field('Adresse mail','email')+field('Numéro de téléphone','tel')+field('Créneau souhaité','datetime-local',False),'Demander ce rendez-vous','narrow'))

broch=head('','Télécharger la brochure','Les formules, le détail des prestations et les tarifs 2027.')+sec('<div class="split">'+form(field('Prénom')+field('Adresse mail','email')+field('Numéro de téléphone','tel',False)+AG,'Recevoir les brochures','')+'<div id="dl"><h2>Agence d’Étampes</h2><ul class="links"><li><a download href="brochures/formules-voiture-etampes-2027.pdf">Formules voiture 2027</a></li><li><a download href="brochures/moto-etampes-2027.pdf">Permis moto et 2 roues 2027</a></li><li><a download href="brochures/tarifs-unitaires-etampes-2027.pdf">Tarifs unitaires 2027</a></li></ul><p>'+TODO("brochures de Pithiviers")+'</p></div></div>')

home=f'''<div class="hero2"><div class="wrap"><div><p class="eyebrow">Étampes et Pithiviers, depuis 2015</p><h1>Votre permis,<br><em>auto et moto</em></h1><p>Une façon d’apprendre à conduire adaptée à vos besoins et à votre rythme.</p><p class="acts">{btn("#/inscription","Je m’inscris","solid")}{btn("#/brochure","Télécharger la brochure","line")}</p></div><div class="visuel">{img(VOL,"Mains sur un volant")}<span class="pastille p1"><b>Qualiopi</b>certification qualité</span><span class="pastille p2"><b>3x</b>sans frais</span></div></div></div>
<div class="ruban"><div class="piste"><ul ><li>Permis B</li><li>Boîte automatique</li><li>Conduite accompagnée</li><li>Moto A1 et A2</li><li>Code de la route</li><li>Post-permis</li><li>3x sans frais</li><li>Permis à 1 € par jour</li></ul><ul aria-hidden=true><li>Permis B</li><li>Boîte automatique</li><li>Conduite accompagnée</li><li>Moto A1 et A2</li><li>Code de la route</li><li>Post-permis</li><li>3x sans frais</li><li>Permis à 1 € par jour</li></ul></div></div>
{sec('<div class="split"><div><h2>Qui sommes-nous ?</h2><p>Depuis 2015, une équipe d’enseignants diplômés à Étampes et à Pithiviers. Toujours proches de nos élèves, nous faisons de leur réussite et de leur sécurité nos priorités.</p><p class="acts">'+btn("#/qui","Découvrir l’équipe","solid")+'</p></div><ul class="equipe">'+''.join(f'<li style="--c:var(--{c})"><span aria-hidden="true">{n[0]}</span><div><b>{n}</b>{r}</div></li>' for n,r,c in [('Laetitia Gosselin','Gérante','pink'),('Jimmy Angoston','Gérant et responsable pédagogique','violet'),('Steeve Peinal','Référent handicap','blue')])+'</ul></div>')}
{sec('<div class="doors"><a href="#/etampes">'+img(E91,"Agence d’Étampes")+'<span><b>Étampes</b>09 84 18 76 14</span></a><a href="#/pithiviers">'+img(P45,"Agence de Pithiviers")+'<span><b>Pithiviers</b>02 38 34 51 15</span></a></div>')}
{sec('<h2>Trouvez votre formule</h2>'+tabs('h'),'tint')}
{sec('<h2>De l’inscription au permis</h2>'+steps)}
{sec('<h2>Financez votre permis</h2>'+finance,'sombre')}
{sec('<h2>Quel permis pour vous ?</h2><div class="bento">'+'<a class="tuile grande" href="#/permis-b">'+img(E91,"Agence d’Étampes")+'<span><b>Permis B</b>Boîte manuelle ou automatique</span></a><a class="tuile haute" href="#/permis-moto">'+img(MOTO,"Moto de formation")+'<span><b>Moto</b>A1, A2 et passerelle A</span></a><a class="tuile rose" href="#/aac"><span><b>Conduite accompagnée</b>Dès 15 ans</span></a><a class="tuile bleue" href="#/code"><span><b>Code de la route</b>En salle ou en ligne</span></a><a class="tuile verte" href="#/post-permis"><span><b>Post-permis</b>Une journée de 7 heures</span></a></div>')}
{sec(rate("de COCO Auto-école"),'tint')}
{sec('<h2>Ils ont appris avec nous</h2>'+quotes+'<p>'+btn("https://www.opinionsystem.fr/fr-fr/certificate/16368","Déposer ou consulter les avis","line")+'</p>')}
{sec('<h2>Vos questions</h2>'+''.join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q,a in [('Où se trouvent les agences COCO Auto-école ?','Au 28 rue Paul Doumer à Étampes (91150) et au 9 bis Mail Ouest à Pithiviers (45300).'),('Quels permis peut-on préparer ?','Le permis B en boîte manuelle ou automatique, l’AAC, la conduite supervisée et les permis moto A1, A2 et passerelle A.'),('Combien coûte le permis B à Étampes en 2027 ?','Les formules vont de 900 € (13 leçons en boîte automatique) à 1 865 € (35 leçons), hors inscription (125 €), évaluation (60 €) et fabrication du permis (30 €).'),('Peut-on payer en plusieurs fois ?','Oui, en 3 fois sans frais. Le permis à 1 € par jour, le CPF et la mission locale sont aussi des solutions possibles.')]))}
<div class="final"><div class="wrap"><h2>Prêt à prendre la route ?</h2><p>Passez nous voir ou prenez rendez-vous, en agence ou en visioconférence.</p><p class="acts">{btn("#/rdv","Prendre rendez-vous","white")}{btn("#/inscription","Je m’inscris","contour")}</p></div></div>'''

formations=head('','Nos formations','Voiture, moto, conduite accompagnée et formations complémentaires.')+sec(cards([(t,f'<p>{d}</p>'+more(k)) for k,t,d in [('permis-b','Permis B','Boîte manuelle ou automatique.'),('aac','Conduite accompagnée','Dès 15 ans.'),('supervisee','Conduite supervisée','Dès 18 ans.'),('permis-moto','Moto A2 et A','Plateau puis circulation.'),('passerelle','Passerelle boîte manuelle','7 heures de formation.'),('code','Code de la route','En salle, en ligne ou en stage accéléré.'),('post-permis','Post-permis','Une journée pour les jeunes conducteurs.'),('evaluation','Évaluation de départ','Obligatoire avant de commencer.'),('lecons','Leçons de conduite','Un apprentissage à votre rythme.'),('parcours','Parcours de formation','Du code à la conduite.'),('enjeux','Les enjeux','Pourquoi bien se former.')]])+f'<p>{btn("#/tarifs","Voir les tarifs","solid")} {btn("#/rdv","Prendre rendez-vous","line")}</p>')+sec('<h2>Le parcours</h2>'+steps,'tint')

tarifs=head('','Formules et tarifs','Des prix affichés, et le détail de ce que comprend chaque formule.',f'<p class="acts">{btn("#/brochure","Télécharger la brochure","white")}</p>')+sec('<h2>Les formules</h2>'+tabs('t'),'tint')+sec('<h2>Prestations à l’unité</h2><div class="tables">'+unit+'</div><p class="note">Prix TTC valables au 05/01/2027, agence d’Étampes.</p>')
financement=head('','Financements','Plusieurs solutions pour étaler ou réduire le coût de votre permis.',f'<p class="acts">{btn("#/rdv","En parler en rendez-vous","white")}</p>')+sec(finance,'sombre')

handicap=head('','Auto-école et handicap','Conduire est un droit pour tous. Nous adaptons la formation à vos besoins.')+sec(cards([('Votre référent','<p>Steeve Peinal, référent handicap, vous accompagne dans vos démarches. Une visite chez un médecin agréé est obligatoire.</p>'),('Aménagements','<p>Handicaps physiques et auditifs, dyslexie, dyspraxie, dysphasie : les épreuves et les véhicules peuvent être aménagés.</p>'),('Candidats sourds ou malentendants','<p>Des sessions spécialisées sont organisées au moins deux fois par an, avec interprète en langue des signes ou dispositif adapté.</p>'),('Code aménagé','<p>Sur justificatif : RQTH ou MDPH, aménagements de l’Éducation nationale, ou certificat médical de moins de 6 mois.</p>'),('Examen pratique','<p>Présence possible d’un expert ou d’un accompagnateur, temps supplémentaire si nécessaire.</p>'),('Véhicule adapté','<p>Moins de 10 ans (sauf exception), doubles commandes et rétroviseurs supplémentaires.</p>')])+f'<p>{btn("#/rdv","Prendre rendez-vous","solid")}</p>')

demarches=head('','Vos démarches','Les accès officiels, réunis au même endroit.')+sec(cards([('ANTS et numéro NEPH',f'<p>La demande se fait sur le site officiel. Après inscription, nous pouvons la faire pour vous (20 €).</p><p>{btn("https://ants.gouv.fr/","Aller sur l’ANTS","line")}</p>'),('Rendez-vous permis',f'<p>Gérez votre rendez-vous sur votre espace candidat officiel.</p><p>{btn("https://candidat.permisdeconduire.gouv.fr/","Mon espace candidat","line")}</p>'),('Résultats du permis',f'<p>Vos résultats sont consultables en ligne sur votre espace officiel.</p><p>{btn("https://candidat.permisdeconduire.gouv.fr/","Voir mon résultat","line")}</p>')]))

qui=head('','Qui sommes-nous ?','Depuis 2015, une équipe d’enseignants diplômés à Étampes et à Pithiviers.')+sec(f'<div class="split">{img(VOL,"Mains sur un volant","ph")}<div><h2>L’équipe</h2><p>Chaque moniteur est diplômé de l’enseignement de la conduite. Toujours proches de nos élèves, nous faisons de leur réussite et de leur sécurité nos priorités.</p><p>Gérants : Laetitia Gosselin et Jimmy Angoston. Responsable pédagogique : Jimmy Angoston (autorisation d’enseigner A1909100480). Référent handicap : Steeve Peinal.</p><p>{TODO("photos et prénoms de l’équipe")}</p></div></div>')+sec('<h2>Nos véhicules</h2><p>'+TODO("photos des voitures devant la nouvelle vitrine")+'</p>'+img(MOTO,"Moto de formation","moto"),'tint')+sec('<h2>Recrutement</h2><p>Envie de rejoindre l’équipe ou de devenir enseignant de la conduite ? Nos partenaires formation :</p>'+cards([('Centre de formation Bellifontaine',''),('Éducaser',''),('AFTRAL','')])+'<p></p>'+form(field('Nom et prénom')+field('Adresse mail','email')+field('CV','file'),'Envoyer ma candidature','narrow'))+sec('<h2>La vie de l’auto-école</h2><p>Nos réussites et actualités sont sur <a href="https://www.facebook.com/cocoautoecole4591/">Facebook</a>, <a href="https://www.instagram.com/cocoautoecole4591/">Instagram</a> et <a href="https://www.tiktok.com/@cocopithiviers45">TikTok</a>.</p><p>'+TODO("photos d’élèves ayant donné leur accord")+'</p>','tint')

regles=head('','Nos règles','La charte et le règlement intérieur de l’auto-école.')+sec(cards([('La charte',f'<p>{btn("#/charte","Lire la charte","line")}</p>'),('Règlement intérieur',f'<p>{btn("#/reglement-interieur","Lire le règlement","line")}</p>')],'g2'))

def docs(items): return cards([(t,f'<p>{d}</p><p>{a}</p>') for t,d,a in items])
def pdf(f): return f'<a class="btn line" download href="brochures/{f}.pdf">Télécharger (PDF)</a>'
def see(u): return btn("https://cocoautoecole.fr/"+u,"Consulter","line")
label=head('','Label et documents','Notre label qualité, nos agréments et tous nos documents réunis au même endroit.')+sec('<h2>Label qualité</h2>'+docs([('Certification Qualiopi','La certification qualité de l’auto-école.',TODO("logo officiel et certificat"))]))+sec('<h2>Agréments</h2>'+docs([('Agence d’Étampes','Agrément E2309100080<br>SIRET 949 407 381 00027',TODO("arrêté d’agrément")),('Agence de Pithiviers','Agrément E 2004500050<br>SIRET 88470854600020',TODO("arrêté d’agrément"))]),'tint')+sec('<h2>Formules et tarifs 2027</h2>'+docs([('Formules voiture','Agence d’Étampes',pdf("formules-voiture-etampes-2027")),('Permis moto et 2 roues','Agence d’Étampes',pdf("moto-etampes-2027")),('Tarifs unitaires','Agence d’Étampes',pdf("tarifs-unitaires-etampes-2027")),('Agence de Pithiviers','Formules et tarifs',TODO("documents 2027"))]))+sec('<h2>Règlement et informations légales</h2>'+docs([('La charte','Nos engagements.',btn("#/charte","Consulter","line")),('Règlement intérieur','Les règles de l’auto-école.',btn("#/reglement-interieur","Consulter","line")+' '+pdf("reglement-interieur")),('Mentions légales','Éditeur du site.',btn("#/mentions","Consulter","line")),('Confidentialité','Vos données personnelles.',btn("#/confidentialite","Consulter","line")),('Programme post-permis','Formation complémentaire.',pdf("programme-post-permis")),('Cookies','Gestion des traceurs.',see("cookies-auto-ecole/"))]),'tint')

pages={'':home,'formations':formations,'tarifs':tarifs,'financement':financement,'etampes':et,'pithiviers':pi,'handicap':handicap,'demarches':demarches,'qui':qui,'regles':regles,'label':label,'inscription':inscription,'rdv':rdv,'brochure':broch}
pages.update({k:detail(k) for k in DETAIL})
nav=[('','Accueil'),('formations','Formations'),('tarifs','Tarifs'),('financement','Financements'),('pithiviers','Pithiviers'),('etampes','Étampes'),('demarches','Démarches'),('label','Label')]
links=''.join(f'<a href="#/{k}">{v}</a>' for k,v in nav)
ld={"@context":"https://schema.org","@graph":[{"@type":"DrivingSchool","name":f"COCO Auto-école {c}","telephone":t,"url":"https://cocoautoecole.fr/","address":{"@type":"PostalAddress","streetAddress":a,"postalCode":z,"addressLocality":c,"addressCountry":"FR"}} for c,a,z,t in [('Étampes','28 rue Paul Doumer','91150','+33984187614'),('Pithiviers','9 bis Mail Ouest','45300','+33238345115')]]}
css=(R/'v2.css').read_text(); js=(R/'v2.js').read_text()
body=''.join(f'<div class="page" data-p="{k}" hidden>{v}</div>' for k,v in pages.items())
used=[n for n in (LOGO,MOTO,P45,E91,VOL)]
html=f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>COCO Auto-école, maquette du nouveau site</title><meta name="description" content="Auto-école auto et moto à Étampes et Pithiviers : permis B, conduite accompagnée, permis A1 et A2, tarifs 2027 et financements."><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><style>{fonts}{css}</style></head><body>
<header class="top"><div class="wrap"><a href="#/" class="logo">{img(LOGO,"Auto-École by Coco")}</a><nav aria-label="Menu principal">{links}</nav><div class="hbtn">{btn("#/rdv","Prendre RDV","line")}{btn("#/inscription","Je m’inscris","solid")}</div><button class="burger" aria-expanded="false">Menu</button></div></header>
<main>{body}</main>
<footer class="foot"><div class="wrap"><div><span class="chip">{img(LOGO,"Auto-École by Coco")}</span></div><div><b>Étampes</b>28 rue Paul Doumer, 91150<br>09 84 18 76 14<br>Agrément E2309100080</div><div><b>Pithiviers</b>9 bis Mail Ouest, 45300<br>02 38 34 51 15<br>Agrément E 2004500050</div><div><b>Informations</b><a href="#/label">Label et documents</a><br><a href="#/handicap">Handicap</a><br><a href="#/regles">Nos règles</a><br><a href="#/brochure">Brochure</a><br><a href="#/mentions">Mentions légales</a><br><a href="#/confidentialite">Confidentialité</a><br><a href="https://cocoautoecole.fr/cookies-auto-ecole/">Cookies</a></div></div></footer>
<div class="bar"><a href="#/call">Appeler</a><a href="#/brochure">Brochure</a><a href="#/inscription">S’inscrire</a></div>
<dialog id="call"><h3>Appeler une agence</h3><p>{btn("tel:0984187614","Étampes : 09 84 18 76 14","solid")}</p><p>{btn("tel:0238345115","Pithiviers : 02 38 34 51 15","solid")}</p><form method="dialog"><button class="btn line">Fermer</button></form></dialog>
<script>const IMG={json.dumps({n:uri(n) for n in used})};{js}</script></body></html>'''
(R.parent/'v2'/'index.html').write_text(html)
