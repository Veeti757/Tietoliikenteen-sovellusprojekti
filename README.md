# Tietoliikenteen-sovellusprojekti

## Projektin kuvaus

Projektin tavoitteena on lukea kiihtyvyysanturin mittausarvoja nRF5340 DK -kehitysalustalla ja myöhemmin hyödyntää mittausdataa Raspberry Pi -laitteella.

## Käytettävät laitteet

- **nRF5340 DK** – kehitysalusta
- **GY-61 (ADXL335)** – kolmiakselinen kiihtyvyysanturi
- **Raspberry Pi** – mittausdatan vastaanottamiseen ja käsittelyyn
- **Koekytkentälevy** – komponenttien kytkemiseen

## Ohjelmistot ja työkalut

- Visual Studio Code
- nRF Connect SDK
- Zephyr RTOS
- C-ohjelmointikieli
- Git ja GitHub

## Kiihtyvyysanturin lukeminen

GY-61-kiihtyvyysanturi mittaa kiihtyvyyttä kolmella akselilla:

- X-akseli
- Y-akseli
- Z-akseli

Anturi tuottaa analogisia jännitesignaaleja, jotka luetaan nRF5340 DK:n ADC-muuntimella.

## Asennon tunnistaminen

Kiihtyvyysanturin X-, Y- ja Z-akselien mittausarvojen
perusteella määritetään laitteen asento.

Mittausarvoja vertailemalla voidaan tunnistaa laitteen
kuusi eri asentoa. Tunnistettu asento muutetaan
numeeriseksi arvoksi tiedonsiirtoa varten.

## Bluetooth Low Energy (BLE)

Langaton tiedonsiirto toteutetaan Bluetooth Low Energy
-teknologialla.

nRF5340 DK toimii BLE-oheislaitteena (Peripheral),
joka välittää anturin tietoja vastaanottavalle laitteelle.

Tiedonsiirrossa hyödynnetään GATT-palveluita ja
karakteristiikkoja. Toteutuksessa hyödynnetään Nordic
Developer Academyn esimerkkikoodeja.

## Raspberry Pi

Raspberry Pi toimii mittausdatan vastaanottajana
ja käsittelijänä.

Laitetta hallitaan SSH-etäyhteyden avulla, jolloin
ohjelmistoja voidaan kehittää ja suorittaa toiselta
tietokoneelta verkkoyhteyden välityksellä.

## Testaus ja ongelmanratkaisu

Projektin aikana testattiin anturin kytkentöjä,
ADC-mittauksia, asennon tunnistamista ja langatonta
tiedonsiirtoa.

Anturin toimintaa tutkittiin yleismittarilla sekä
tulostamalla mittausarvoja terminaaliin.

Järjestelmän eri osia kehitettiin ja testattiin
erikseen ennen niiden yhdistämistä kokonaisuudeksi.


## Projektin arkkitehtuuri

Alla oleva kaavio kuvaa projektin laitteita, ohjelmistoja ja suunniteltuja tiedonsiirtoyhteyksiä.

![Projektin arkkitehtuurikaavio](images/arkkitehtuurikuva.png)

## Tekijät

Veeti Kokkonen
