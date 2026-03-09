README - Seminar Python + Streamlit + notiuni de baza pentru test



Acest fisier contine lucrurile de baza pe care trebuie sa le retii pentru seminar si pentru test.



==================================================

1\. PYTHON DE BAZA

==================================================



Tipuri de date:

\- int = numar intreg

\- float = numar real

\- complex = numar complex

\- str = text



Functii utile:

\- type(x) = afla tipul variabilei

\- int(x) = conversie la int

\- float(x) = conversie la float

\- str(x) = conversie la string



Stringuri:

\- a\[1] = caracterul de pe pozitia 1

\- a\[2:5] = subsecventa

\- strip() = elimina spatiile de la capete

\- len() = lungime

\- lower() = litere mici

\- upper() = litere mari

\- replace() = inlocuieste text

\- split() = sparge stringul in bucati



Variabile:

\- nu trebuie declarat tipul

\- sunt case-sensitive

\- isi pot schimba tipul



==================================================

2\. COLECTII DE DATE

==================================================



Lista \[]

\- ordonata

\- modificabila

\- accepta duplicate



Functii importante:

\- append()

\- insert()

\- remove()

\- pop()

\- del

\- clear()

\- len()

\- sort()

\- reverse()



Tuplu ()

\- ordonat

\- nemodificabil

\- accepta duplicate



Set {}

\- neordonat

\- fara duplicate

\- nu are index



Functii utile:

\- add()

\- remove()

\- union()

\- intersection()



Dictionar {}

\- perechi cheie: valoare

\- acces prin cheie

\- modificabil



Functii utile:

\- get()

\- keys()

\- values()

\- items()

\- update()

\- pop()



==================================================

3\. OPERATORI

==================================================



Operatori aritmetici:

\- +

\- -

\- \*

\- /

\- %

\- \*\*

\- //



Operatori de comparatie:

\- ==

\- !=

\- >

\- <

\- >=

\- <=



Operatori logici:

\- and

\- or

\- not



Operatori de apartenenta:

\- in

\- not in



Operatori de identitate:

\- is

\- is not



==================================================

4\. STRUCTURI DE CONTROL

==================================================



if / elif / else

Exemplu:



if x < 0:

&nbsp;   print("negativ")

elif x == 0:

&nbsp;   print("zero")

else:

&nbsp;   print("pozitiv")



Important:

\- indentarea conteaza



for

\- parcurge liste, stringuri, range

\- break = opreste bucla

\- continue = sare iteratia curenta



range()

\- range(6)

\- range(2, 6)

\- range(2, 30, 3)



while

\- ruleaza cat timp conditia e adevarata

\- ai grija la incrementare, altfel faci bucla infinita



==================================================

5\. FUNCTII

==================================================



Functie simpla:



def f(x):

&nbsp;   return x \*\* 2



Parametru implicit:



def f(x=100):

&nbsp;   return x \*\* 2



input()



x = int(input("Introdu numarul: "))



lambda

\- functie scurta, scrisa pe o linie



Exemplu:



x = lambda a: a + 10



Foarte utila la sortari si expresii scurte.



==================================================

6\. CE SA STII LA EXERCITII PYTHON

==================================================



Tipare importante:

\- citire valori in lista

\- sortare crescatoare / descrescatoare

\- prelucrare elemente din lista

\- intersectie intre liste

\- modificare valori in dictionare

\- functie pentru numar prim

\- lambda la sortare



Exemple:



lista.sort()

lista.sort(reverse=True)

lista.sort(key=len)



for x in lista1:

&nbsp;   if x in lista2:

&nbsp;       print(x)



==================================================

7\. STREAMLIT - LUCRURILE DE BAZA

==================================================



Afisare:

\- st.write() = afisare generala

\- st.dataframe() = tabel interactiv

\- st.table() = tabel static



Selectie:

\- st.selectbox() = alegi o optiune

\- st.radio() = alegi o optiune

\- st.checkbox() = bifat / debifat

\- st.multiselect() = alegi mai multe optiuni



Input:

\- st.slider() = alegi o valoare sau interval

\- st.number\_input() = introduci un numar

\- st.text\_input() = introduci text



Layout:

\- st.columns() = coloane

\- st.tabs() = taburi

\- st.expander() = sectiune pliabila



Mesaje:

\- st.success()

\- st.warning()

\- st.error()

\- st.info()



Grafice:

\- st.plotly\_chart() = grafic interactiv



Download:

\- st.download\_button() = descarcare fisier



Formuri:

\- st.form() = grupeaza inputuri

\- st.form\_submit\_button() = trimite formularul



Metrici:

\- st.metric() = afisare indicatori importanti



Incarcare:

\- st.spinner() = mesaj de asteptare



Memorie intre rerulari:

\- st.session\_state = pastreaza valori intre interactiuni



==================================================

8\. NOTIUNI DE BAZA PE DATE SI ML

==================================================



Missing values:

\- SimpleImputer

&nbsp;   - mean

&nbsp;   - median

&nbsp;   - most\_frequent

\- KNNImputer



Scalare:

\- StandardScaler() = standardizare

\- MinMaxScaler() = aduce valorile intr-un interval



Encoding:

\- One-Hot Encoding = coloane 0/1

\- Label Encoding = transforma categorii in numere



Outlieri:

Metoda IQR:

\- Q1

\- Q3

\- IQR = Q3 - Q1



Limite:

\- Q1 - 1.5 \* IQR

\- Q3 + 1.5 \* IQR



Selectie de variabile:

\- VarianceThreshold = elimina variabile cu varianta mica



Corelatie:

\- .corr() = matrice de corelatie

\- corelatie mare = variabile foarte asemanatoare



Feature engineering:

Exemple:

\- price\_per\_room

\- rooms\_per\_household



Modele ML importante:

\- train\_test\_split

\- LogisticRegression

\- RandomForestClassifier

\- accuracy\_score



==================================================

9\. CE MERITA INVATAT CEL MAI BINE

==================================================



Invata foarte bine:

1\. tipuri de date si conversii

2\. liste, tupluri, seturi, dictionare

3\. if, for, while

4\. functii cu def si lambda

5\. append, remove, sort, len, get

6\. widgeturile Streamlit de baza

7\. missing values

8\. scaling

9\. encoding

10\. outliers

11\. corelatie

12\. train/test split

13\. logistic regression

14\. random forest



==================================================

10\. VARIANTA FOARTE SCURTA DE INVATAT PE DE ROST

==================================================



\- lista = ordonata, modificabila

\- tuplu = ordonat, nemodificabil

\- set = fara duplicate

\- dictionar = cheie-valoare

\- if = decizie

\- for = parcurgere

\- while = repetare

\- def = functie

\- lambda = functie scurta

\- st.selectbox = o alegere

\- st.multiselect = mai multe alegeri

\- st.checkbox = bifat / debifat

\- st.slider = alegere valoare

\- st.form = grupare inputuri

\- st.session\_state = memorie intre rerulari



==================================================

11\. CONCLUZIE

==================================================



Pentru test, accentul trebuie pus pe:

\- sintaxa Python de baza

\- tipurile de colectii

\- structurile de control

\- functii

\- exercitii simple pe liste si dictionare

\- widgeturi Streamlit

\- notiuni introductive de prelucrare a datelor si ML

