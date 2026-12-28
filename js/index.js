const W={"freundin": ["Alles Liebe zum Geburtstag! Schön, dass es dich gibt.", "Auf dich, auf uns und auf ein neues Lebensjahr voller schöner Momente!"], "mama": ["Liebe Mama, danke für alles. Ich wünsche dir Gesundheit, Glück und viele frohe Stunden.", "Für die beste Mama der Welt: Alles Gute zum Geburtstag!"], "kollegin": ["Herzlichen Glückwunsch zum Geburtstag und einen schönen Tag mit allem, was dir Freude macht.", "Alles Gute zum Geburtstag! Danke für die tolle Zusammenarbeit."], "rund": ["Herzlichen Glückwunsch zum runden Geburtstag! Auf viele weitere gute Jahre.", "Ein neues Jahrzehnt beginnt: Alles Liebe und viel Freude dabei!"]};
function anlaesse(){return Object.keys(W);}
function wuensche(a="freundin"){return [...W[a]];}
function zufall(a){const p=a?W[a]:Object.values(W).flat();return p[Math.floor(Math.random()*p.length)];}
module.exports={anlaesse,wuensche,zufall,WUENSCHE:W};
