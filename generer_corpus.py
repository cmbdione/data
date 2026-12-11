#@title Génération du corpus fictif
import random, re
from datetime import date, timedelta

PRENOMS=["Moussa","Awa","Ibrahima","Fatou","Cheikh","Aminata","Mamadou","Khady","Ousmane","Seynabou","Abdoulaye","Mariama","Pape","Ndeye","Modou","Rokhaya","Samba","Coumba","Alioune","Astou"]
NOMS=["Ndiaye","Diop","Fall","Sow","Gueye","Ba","Sarr","Faye","Thiam","Diallo","Mbaye","Sy","Seck","Cissé","Kane","Niang","Camara","Diouf","Ndao","Toure"]
VILLES=["Dakar","Saint-Louis","Thiès","Kaolack","Ziguinchor","Touba","Louga","Tambacounda","Kolda","Fatick","Mbour","Matam"]
PAYS=["la France","le Maroc","le Mali","la Côte d'Ivoire","la Chine","le Brésil","le Ghana"]
PRODUITS=["riz","mil","oignon","arachide","sucre","huile","poisson","ciment"]
MALADIES=["le paludisme","la rougeole","la dengue","la tuberculose","la fièvre jaune"]
CLUBS=["l'AS Linguère","le Stade de Mbour","l'US Ouakam","l'Étoile de Louga","le Diambars de Saly","l'AS Thiès"]
PARTIS=["l'Alliance pour le Progrès","la Coalition Citoyenne","le Mouvement du Renouveau","le Front Populaire"]
ENTREPRISES=["Baobab Énergie","Sahel Logistique","Téranga Foods","Lac Rose Industries","Casamance Agro","Atlantique Pêche"]
UNIVS=["l'Université de Thiès","l'Université de Ziguinchor","l'Université de Saint-Louis","l'Université de Dakar"]
MINISTERES=["de la Santé","de l'Éducation nationale","de l'Économie","de l'Agriculture","de la Jeunesse","de l'Énergie"]
REFORMES=["la fiscalité locale","le code électoral","la décentralisation","le foncier","le système de retraite"]
DOMAINES=["l'informatique","la biologie","l'agronomie","l'énergie solaire","les sciences de l'eau"]
SPORTS=["basket","football","lutte","handball"]
def pers(r): return r.choice(PRENOMS)+" "+r.choice(NOMS)
def pct(r,a=1,b=12): return str(r.randint(a,b))+","+str(r.randint(0,9))
def score(r): return f"{r.randint(0,4)}-{r.randint(0,3)}"
def ville(r): return r.choice(VILLES)

# (type, template) ; types for gold entities are recorded through slots
T={
"politique":{
 "titres":[
  "{PER}, ministre {MIN}, présente le projet de loi sur {REF}",
  "L'Assemblée nationale adopte le budget du ministère {MIN}",
  "Les députés débattent de la réforme de {REF}",
  "{PER} reçoit une délégation venue de {PAYS} à {LOC}",
  "Élections locales : {PARTI} dévoile ses candidats à {LOC}",
  "Le gouvernement promet un dialogue sur {REF}",
  "Conseil des ministres : un décret sur {REF} est adopté"],
 "phrases":[
  "Le gouvernement a annoncé mardi une réforme de {REF}.",
  "Les députés de l'opposition ont critiqué le texte lors de la séance plénière.",
  "Le Premier ministre a promis un dialogue avec les partis politiques et la société civile.",
  "Le projet de loi sera examiné par la commission des lois avant le vote.",
  "{PER} a évoqué la coopération avec {PAYS} lors d'une audience au palais.",
  "Le conseil des ministres a adopté un décret relatif à {REF}.",
  "La campagne électorale s'ouvre à {LOC} avec des meetings des principaux partis.",
  "{PARTI} dénonce un manque de transparence dans le processus électoral.",
  "Le texte doit être voté avant la fin de la session parlementaire.",
  "Le ministre a défendu son bilan devant les élus de la nation."]},
"economie":{
 "titres":[
  "Le prix du {PROD} augmente de {PCT} % sur les marchés de {LOC}",
  "La croissance atteint {PCT} % au troisième trimestre",
  "{ENT} annonce l'ouverture d'une usine à {LOC}",
  "Le port de Dakar enregistre une hausse du trafic de conteneurs",
  "Exportations de {PROD} : une progression de {PCT} % en un an",
  "Inflation : les prix du {PROD} inquiètent les ménages",
  "{ENT} recrute {NUM} jeunes diplômés"],
 "phrases":[
  "Selon l'agence nationale de la statistique, l'inflation reste contenue à {PCT} %.",
  "Les exportations de {PROD} progressent grâce à la demande européenne.",
  "Les commerçants dénoncent la hausse des prix du {PROD} et la baisse du pouvoir d'achat.",
  "La banque centrale maintient son taux directeur afin de soutenir l'investissement.",
  "Le secteur du numérique crée de nouveaux emplois pour les jeunes.",
  "{ENT} prévoit un investissement de {NUM} millions de francs CFA dans la région de {LOC}.",
  "Les importations de {PROD} ont augmenté de {PCT} % sur les six derniers mois.",
  "Les producteurs réclament un prix plancher pour protéger leurs revenus.",
  "Le déficit commercial se réduit légèrement, selon les chiffres du ministère de l'Économie.",
  "Les entreprises locales demandent un allègement des charges fiscales."]},
"sport":{
 "titres":[
  "{CLUB} s'impose face à {CLUB2} ({SCORE}) au stade de {LOC}",
  "Les Lions se préparent pour le match de qualification",
  "{PER} signe un contrat avec {CLUB}",
  "Lutte : {PER} bat {PER2} devant des milliers de supporters",
  "L'équipe nationale de {SPORT} remporte le tournoi",
  "{CLUB} accroche un nul ({SCORE}) à domicile",
  "Championnat : {CLUB} prend la tête du classement"],
 "phrases":[
  "Le match s'est terminé sur le score de {SCORE} après une seconde période intense.",
  "L'entraîneur s'est dit satisfait de la prestation de ses joueurs.",
  "Les supporters ont rempli les tribunes du stade malgré la pluie.",
  "Le championnat reprend dimanche avec une rencontre très attendue.",
  "Le gardien a réalisé plusieurs arrêts décisifs.",
  "{PER} a ouvert le score dès la dixième minute.",
  "La fédération a annoncé la liste des joueurs retenus pour la prochaine sélection.",
  "Le tournoi de {SPORT} réunit huit équipes à {LOC}.",
  "L'arbitre a sifflé la fin de la rencontre sous les applaudissements du public.",
  "Les joueurs ont repris l'entraînement en vue du prochain match."]},
"sante":{
 "titres":[
  "Le ministère de la Santé lance une campagne de vaccination contre {MAL}",
  "{MAL_C} : les cas en baisse à {LOC}",
  "L'hôpital de {LOC} reçoit de nouveaux équipements",
  "{MAL_C} : les autorités appellent à la vigilance",
  "Santé : {NUM} nouveaux postes de santé ouverts dans la région de {LOC}",
  "Campagne de sensibilisation contre {MAL} à {LOC}"],
 "phrases":[
  "Les agents de santé visiteront les villages pour vacciner les enfants de moins de cinq ans.",
  "Le nombre de cas de {MAL} a diminué de {PCT} % depuis le début de l'année.",
  "Les médecins recommandent l'usage de moustiquaires et des consultations précoces.",
  "Le centre de santé manque encore de personnel et de médicaments.",
  "L'organisation mondiale de la santé salue les progrès enregistrés par les autorités sanitaires.",
  "{PER}, médecin-chef du district de {LOC}, appelle la population à se faire vacciner.",
  "L'hôpital a reçu des lits, des respirateurs et du matériel de laboratoire.",
  "Les infirmiers réclament de meilleures conditions de travail.",
  "Une campagne de dépistage gratuit sera organisée dans les quartiers.",
  "La saison des pluies favorise la prolifération des moustiques."]},
"education":{
 "titres":[
  "{UNIV} ouvre de nouvelles formations en {DOM}",
  "Baccalauréat : un taux de réussite de {PCT} %",
  "Rentrée scolaire : les enseignants réclament de meilleures conditions",
  "Bourses : les étudiants de {UNIV} attendent leurs paiements",
  "{PER} soutient une thèse sur {DOM} à {LOC}",
  "Des laboratoires de recherche recrutent des doctorants en {DOM}"],
 "phrases":[
  "Les étudiants ont repris les cours après plusieurs semaines de perturbations.",
  "Le ministère de l'Enseignement supérieur promet la construction de nouveaux amphithéâtres.",
  "Les enseignants demandent le paiement des heures supplémentaires.",
  "Le taux de réussite au baccalauréat progresse de {PCT} points.",
  "Les laboratoires de recherche de {UNIV} recrutent des doctorants en {DOM}.",
  "{PER}, professeur à {UNIV}, plaide pour un renforcement de la recherche en {DOM}.",
  "Les classes sont surchargées et les salles manquent dans plusieurs établissements.",
  "Un nouveau master en {DOM} sera proposé aux étudiants dès la prochaine rentrée.",
  "Les parents d'élèves s'inquiètent du calendrier scolaire.",
  "Les bibliothèques universitaires numérisent leurs fonds documentaires."]},
}
GENERIQUES=["Selon des sources concordantes, la situation reste à suivre.","L'information a été confirmée jeudi par un communiqué officiel.","Les autorités n'ont pas souhaité faire de commentaire supplémentaire.","Des précisions seront données dans les prochains jours.","Cette décision intervient dans un contexte marqué par de fortes attentes de la population."]
SOURCES=["Le Quotidien du Sahel","Sénégal Actu Infos","La Gazette de Téranga"]
# poids mensuels par thème (janvier..décembre)
MOIS={"politique":[2,2,2,2,3,6,3,2,2,2,3,3],"economie":[3,3,3,3,3,3,3,3,3,3,3,3],
      "sport":[7,6,2,2,2,2,2,2,3,3,6,3],"sante":[2,2,2,2,2,3,3,8,8,3,2,2],"education":[2,2,2,2,2,4,6,3,8,7,2,2]}

def _fill(tpl,r,ent):
    def rep(m):
        k=m.group(1)
        if k=="PER": v=pers(r); ent.append((v,"PER"))
        elif k=="PER2": v=pers(r); ent.append((v,"PER"))
        elif k=="LOC": v=ville(r); ent.append((v,"LOC"))
        elif k=="PAYS": v=r.choice(PAYS); ent.append((v.split(' ',1)[-1] if v[:2] in("la","le") else v,"LOC"))
        elif k=="ENT": v=r.choice(ENTREPRISES); ent.append((v,"ORG"))
        elif k in("CLUB","CLUB2"): v=r.choice(CLUBS); ent.append((re.sub(r"^(l'|le |la )","",v),"ORG"))
        elif k=="PARTI": v=r.choice(PARTIS); ent.append((re.sub(r"^(l'|le |la )","",v),"ORG"))
        elif k=="UNIV": v=r.choice(UNIVS); ent.append((v.replace("l'U","U"),"ORG"))
        elif k=="MIN": v=r.choice(MINISTERES)
        elif k=="REF": v=r.choice(REFORMES)
        elif k=="PROD": v=r.choice(PRODUITS)
        elif k=="MAL": v=r.choice(MALADIES)
        elif k=="MAL_C": v=r.choice(MALADIES); v=v[0].upper()+v[1:]
        elif k=="DOM": v=r.choice(DOMAINES)
        elif k=="SPORT": v=r.choice(SPORTS)
        elif k=="PCT": v=pct(r)
        elif k=="NUM": v=str(r.randint(20,900))
        elif k=="SCORE": v=score(r)
        else: v=k
        return v
    out=re.sub(r"\{([A-Z0-9_]+)\}",rep,tpl)
    for a,b in ((" de le "," du "),(" de les "," des "),(" à le "," au "),(" à les "," aux ")): out=out.replace(a,b)
    return out[0].upper()+out[1:]

def _noise(txt,r):
    """Version brute : liens, balises, adresses, téléphones, espaces."""
    if r.random()<0.12: txt+=" Plus d'informations sur https://www.exemple-presse.sn/article/"+str(r.randint(1000,9999))
    if r.random()<0.08: txt+=" Contact : redaction"+str(r.randint(1,9))+"@exemple-presse.sn ou 77 "+str(r.randint(100,999))+" "+str(r.randint(10,99))+" "+str(r.randint(10,99))
    if r.random()<0.10: txt="<p>"+txt+"</p>"
    if r.random()<0.15: txt=txt.replace(". ",".  ",1)
    return txt

def corpus_presse(n=400,seed=7):
    r=random.Random(seed); rows=[]
    themes=list(T)
    for i in range(n):
        th=r.choice(themes)
        mois=r.choices(range(1,13),weights=MOIS[th])[0]
        d=date(2025,mois,r.randint(1,28))
        ent=[]
        titre=_fill(r.choice(T[th]["titres"]),r,[])
        ph=r.sample(T[th]["phrases"],r.randint(2,4))
        if r.random()<0.14:
            autre=r.choice([t for t in themes if t!=th]); ph.insert(r.randint(1,len(ph)),r.choice(T[autre]["phrases"]))
        if r.random()<0.30: ph.insert(r.randint(0,len(ph)),r.choice(GENERIQUES))
        texte=" ".join(_fill(p,r,ent) for p in ph)
        rows.append(dict(id=i,date=d.isoformat(),source=r.choice(SOURCES),theme=th,titre=titre,texte_brut=_noise(texte,r),texte_propre=texte,entites_gold=ent))
    return rows

# ----------- Avis clients (opérateur fictif SahelCom) -----------
ASP={"réseau":[("le réseau","m"),("la connexion","f"),("la couverture","f"),("l'internet mobile","m")],
     "prix":[("le prix du forfait","m"),("les tarifs","mp"),("le coût des appels","m"),("le prix des données","m")],
     "service":[("le service client","m"),("l'accueil en boutique","m"),("le support téléphonique","m"),("les conseillers","mp")],
     "application":[("l'application mobile","f"),("le portail en ligne","m"),("l'application SahelCom","f")],
     "livraison":[("la livraison de la carte SIM","f"),("le délai d'activation","m"),("le retrait en agence","m")]}
def agree(adj,g):
    if adj in("rapide","fiable","catastrophique","inacceptable","passable","satisfaisant"):
        base={"rapide":"rapide","fiable":"fiable","catastrophique":"catastrophique","inacceptable":"inacceptable","passable":"passable","satisfaisant":"satisfaisant"}[adj]
        return base+("s" if g.endswith("p") else "") if adj!="satisfaisant" else "satisfaisant"+("e" if g[0]=="f" else "")+("s" if g.endswith("p") else "")
    f={"excellent":"excellente","parfait":"parfaite","correct":"correcte","lent":"lente","nul":"nulle","décevant":"décevante","mauvais":"mauvaise","cher":"chère","bon":"bonne"}
    b=f[adj] if g[0]=="f" else adj
    return b+("s" if g.endswith("p") and not b.endswith("s") else "")
def est(g): return "sont" if g.endswith("p") else "est"
def nest(g): return "ne sont" if g.endswith("p") else "n'est"
def de(A): return "du "+A[3:] if A.startswith("le ") else ("des "+A[4:] if A.startswith("les ") else ("d'"+A[2:] if A.startswith("l'") else "de "+A))
def fonc(g): return "fonctionnent" if g.endswith("p") else "fonctionne"
def sent(lab,asp,r):
    A,g=r.choice(ASP[asp]); E=est(g); cap=lambda x:x[0].upper()+x[1:]
    if lab=="positif":
        c=r.choice(["adj","satisf","bravo","bonne","nonmauv","merci"])
        if c=="adj": return cap(f"{A} {E} {agree(r.choice(['excellent','rapide','fiable','parfait','correct']),g)}")
        if c=="satisf": return f"Je suis très satisfait {de(A)}"
        if c=="bravo": return f"Bravo pour {A}, vraiment au top"
        if c=="bonne": return cap(f"{A} {'se sont' if g.endswith('p') else 's’est'.replace('’',chr(39))} beaucoup amélioré{'s' if g.endswith('p') else ''}") if g[0]=="m" else cap(f"{A} {'se sont' if g.endswith('p') else 's’est'.replace('’',chr(39))} beaucoup améliorée{'s' if g.endswith('p') else ''}")
        if c=="nonmauv": return cap(f"{A} {nest(g)} pas {agree('mauvais',g)} du tout")
        return f"Jërëjëf pour {A}, très bon travail"
    if lab=="négatif":
        c=r.choice(["adj","decu","nonf","nonsat","cher","honte","jamais","arnaque"])
        if c=="cher" and asp!="prix": c="adj"
        if c=="adj": return cap(f"{A} {E} {agree(r.choice(['catastrophique','lent','nul','décevant','inacceptable']),g)}")
        if c=="decu": return f"Je suis très déçu {de(A)}"
        if c=="nonf": return cap(f"{A} ne {fonc(g)} pas depuis trois jours")
        if c=="nonsat": return cap(f"{A} {nest(g)} pas {agree('satisfaisant',g)}")
        if c=="cher": return cap(f"{A} {E} trop {agree('cher',g)} pour la qualité proposée")
        if c=="honte": return f"Honte à vous pour {A}, vraiment nul"
        if c=="jamais": return f"Je ne recommande pas {A}"
        return f"Quelle arnaque, {A} {E} une catastrophe"
    c=r.choice(["sansplus","autres","depuis","passable","avis","parfois"])
    if c=="sansplus": return cap(f"{A} {E} {agree('correct',g)}, sans plus")
    if c=="autres": return cap(f"{A} {E} comme chez les autres opérateurs")
    if c=="depuis": return f"J'utilise SahelCom depuis deux mois, et {A} {E} {agree('correct',g)}"
    if c=="passable": return cap(f"{A} {E} {agree('passable',g)}, ni {agree('bon',g)} ni {agree('mauvais',g)}")
    if c=="avis": return f"Je n'ai pas d'avis tranché sur {A}"
    return cap(f"{A} {'marchent' if g.endswith('p') else 'marche'} parfois, parfois non")
FIN_POS=[" Merci !"," Je continue avec vous."," Bonne continuation."," Continuez ainsi."]
FIN_NEG=[" Très mécontent."," Je vais résilier mon abonnement."," C'est la troisième fois."," Personne ne répond."]
SMS={"très":"tré","trop":"tro","pas":"pa","vraiment":"vrémen","problème":"pb","service":"servic"}
def corpus_avis(n=420,seed=11):
    r=random.Random(seed); rows=[]
    for i in range(n):
        lab=r.choices(["positif","négatif","neutre"],weights=[40,40,20])[0]
        asp=r.choice(list(ASP))
        s=sent(lab,asp,r)+("." if r.random()<.7 else " !")
        if lab=="positif" and r.random()<.35: s+=r.choice(FIN_POS)
        if lab=="négatif" and r.random()<.40: s+=r.choice(FIN_NEG)
        mixte=False
        if r.random()<.12 and lab!="neutre":
            asp2=r.choice([a for a in ASP if a!=asp]); opp="négatif" if lab=="positif" else "positif"
            t=sent(opp,asp2,r)
            s+=" Mais "+(t[0].lower()+t[1:] if not t.startswith(("Jërëjëf","SahelCom")) else t)+"."
            mixte=True
        if r.random()<.14:
            for k,v in SMS.items(): s=re.sub(r"\b"+k+r"\b",v,s)
        if r.random()<.04:
            A,g=r.choice(ASP[asp]); s=f"Génial, {A} ne {fonc(g)} plus depuis hier... bravo !"; lab="négatif"; mixte=False
        mois=r.choices(range(1,13),weights=[3,3,3,3,3,3,9,4,3,3,3,3] if lab=="négatif" else [3]*12)[0]
        d=date(2025,mois,r.randint(1,28))
        note={"positif":r.choice([4,5,5]),"négatif":r.choice([1,1,2]),"neutre":3}[lab]
        rows.append(dict(id=i,date=d.isoformat(),avis=s,sentiment=lab,aspect=asp,note=note,mixte=mixte))
    return rows


if __name__ == "__main__":
    import json, pandas as pd
    p = pd.DataFrame(corpus_presse())
    p["entites_gold"] = p["entites_gold"].apply(lambda e: json.dumps([list(x) for x in e], ensure_ascii=False))
    p.to_csv("presse_fictive.csv", index=False)
    pd.DataFrame(corpus_avis()).to_csv("avis_fictifs.csv", index=False)
