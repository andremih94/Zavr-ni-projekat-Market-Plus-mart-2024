# Odgovori: Andreja Mihailovic

## Posle prvog dana

raw.prodaja: 3571

raw.kupci: 5030

raw.proizvodi: 60

refined.prodaja: 3538

refined.kupci: 5030

refined.proizvodi: 60

## Drugi dan

MERGE kupaca, ubačeno: 30

MERGE kupaca, ažurirano: 40

## Posle svih pokretanja joba

raw.prodaja: 22948

raw.kupci: 5380

raw.proizvodi: 65

refined.prodaja: 22735

refined.kupci: 5180

refined.proizvodi: 65

refined.kupci sa telefon = null: 109

tabele modela, ime i broj redova, svaka u svom redu ispod ovog:

- dim_datum: 6
- dim_kupac: 5180
- dim_prodavnica: 11
- dim_proizvod: 65
- fact_prodaja: 22735

## Zadatak 7

A. prodavnica sa najvećim prihodom i iznos: Market Plus Online, 4410648.94

A. broj akcija u sporom kodu: 12

A. broj akcija u vašem kodu: 1

A. šta je bilo sporo i šta ste promenili: Spori kod je prvo prikupio listu prodavnica (collect), pa je u petlji za svaku od 11 prodavnica iznova čitao celu tabelu i računao zbir, što je 12 akcija i 11 punih prolaza kroz podatke. Zamenio sam to jednim groupBy('prodavnica_id') sa sum('iznos') nad tabelom fact_prodaja, a naziv prodavnice dobio sam spajanjem sa dim_prodavnica, pa se tabela čita samo jednom i ima samo 1 akciju (display). Koristio sam modelovani sloj (fact i dim tabele) jer smo ga napravili upravo za ovakve analize.

B. broj računa preko 10.000: 340

B. broj akcija u sporom kodu: 1

B. broj akcija u vašem kodu: 1

B. šta je bilo sporo i šta ste promenili: Spori kod je collect()-om povukao sve stavke računa (preko 22 hiljade redova) na driver i tamo ih u Python petlji sabirao po računu, pa se sav posao radio na jednom računaru, a ne u Sparku. Zamenio sam to sa groupBy('racun_id') i sum('iznos') nad tabelom fact_prodaja, pa filter ukupno > 10000 i count(), tako da sabiranje radi Spark distribuirano, a na driver stiže samo jedan broj.

C. kategorija sa najvećim prihodom, iznos i udeo: kozmetika, 4588879.35, 15.53%

C. broj akcija u sporom kodu: 3

C. broj akcija u vašem kodu: 1

C. šta je bilo sporo i šta ste promenili: Spori kod je isti spoj cele prodaje sa proizvodima izvršio tri puta, jednom za count(), jednom za collect() ukupnog prihoda i jednom za display(), pa se podaci čitaju i spajaju tri puta. Zamenio sam to jednim upitom: spoj fact_prodaja sa dim_proizvod, groupBy('kategorija') sa sum('iznos'), a ukupan prihod za udeo računa potupit u istoj koloni, pa je dovoljan jedan display().

D. najprodavaniji proizvod i broj komada za svaki dan, svaki dan u svom redu ispod ovog:

- 2024-03-01: Maramice 100 kom, 246
- 2024-03-02: Maramice 100 kom, 305
- 2024-03-03: Pršuta 100g, 281
- 2024-03-04: Paprika 1kg, 208
- 2024-03-05: Četkica za zube, 218
- 2024-03-06: Kroasan, 199

D. broj akcija u sporom kodu: 13

D. broj akcija u vašem kodu: 1

D. šta je bilo sporo i šta ste promenili: Spori kod je prvo prikupio listu dana (collect), a zatim je u petlji za svaki od 6 dana pokretao dva posebna upita (first() nad prodajom i first() nad proizvodima), što je 13 akcija i svaki dan nova obrada cele tabele. Zamenio sam to jednim upitom nad fact_prodaja: groupBy('datum_key', 'product_id') sa sum('kolicina'), zatim najveći broj komada po danu, pa spoj sa dim_datum i dim_proizvod za datum i naziv, tako da se svi dani izračunaju odjednom uz samo 1 akciju (display).

E. prosečan račun sa karticom: 4526.82

E. prosečan račun bez kartice: 4560.30

E. prodavnica i tip kupca sa najvećim prosečnim računom, i iznos: Market Plus Medijana, bez kartice, 5413.90

E. broj akcija u sporom kodu: 6

E. broj akcija u vašem kodu: 2

E. šta je bilo sporo i šta ste promenili: Spori kod je koristio Python UDF, koji svaki red šalje u Python proces i nazad, a zatim je isti agregirani račun iznova računao pri svakom count() i first() (jednom za ukupan broj računa, po dva puta za svaki tip kupca i još jednom za najveći prosek, ukupno 6 akcija). Zamenio sam UDF ugrađenim filterima (isNotNull/isNull) sa tekstualnom oznakom tipa, a prosek i broj računa po tipu dobio sam jednim groupBy('tip') uz agg(count, avg), pa su dovoljne samo 2 akcije (display i first).