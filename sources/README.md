# Verified source register

This is the list of works Theographia articles may cite. Each entry was checked once, and the check can be repeated at any time with `node scripts/check-citations.mjs`. The machine-readable source of truth is `register.json`; this page is generated from it with `node scripts/check-citations.mjs --table`.

## What "verified" means here

- **Books:** the ISBN exists in the Open Library catalog and its title, publisher and year match this register. That shows the book is real and correctly described. It does **not** show what is on any page.
- **Online texts:** the page loads and contains the expected text. It does not show that the page supports a particular claim.
- **Page and chapter numbers are never recorded here.** Cite a chapter or page in an article only when the text has been read.
- The "Notes" column lists anything the catalog record could not confirm, such as an edition. Confirm those from the title page before citing.

## How to add a work

1. Add an entry to `register.json` with the fields shown by the existing entries (use an ISBN for books, a URL and an `expect` phrase for online texts).
2. Run `node scripts/check-citations.mjs`. Fix the entry until it passes. A failure usually means the ISBN, publisher or year was wrong.
3. Run `node scripts/check-citations.mjs --table` to regenerate this page.

## Not yet verified (do not cite until added above)

McGrath, *Christian Theology: An Introduction*, 6th ed. (Wiley-Blackwell, 2016); remaining volumes of Pelikan, *The Christian Tradition*; remaining volumes of *The Cambridge History of Christianity*; the *New Oxford Annotated Bible*; Barth, *Church Dogmatics*; Grudem, *Systematic Theology*.

## Books

| ID | Author or editor | Title | Publisher | Year | ISBN | Notes |
|---|---|---|---|---|---|---|
| odcc | Cross, F. L., and E. A. Livingstone, eds. | *The Oxford Dictionary of the Christian Church* | Oxford University Press | 2005 | 9780192802903 | Commonly cited as the 3rd edition, revised; the catalog record does not state the edition, so confirm from the title page before citing it. |
| pelikan-ct1 | Pelikan, Jaroslav | *The Emergence of the Catholic Tradition (100-600)* | University of Chicago Press | 1971 | 9780226653716 | Volume 1 of The Christian Tradition: A History of the Development of Doctrine (5 vols.). Other volumes not yet verified. |
| pelikan-creeds | Pelikan, Jaroslav, and Valerie Hotchkiss, eds. | *Creeds and Confessions of Faith in the Christian Tradition* | Yale University Press | 2003 | 9780300093919 | Four volumes with CD-ROM. A standard collection of creed and confession texts. |
| kelly-ecd | Kelly, J. N. D. | *Early Christian Doctrines* | Continuum | 2001 | 9780826452528 | This is a reprint of a work first published in 1958; confirm the edition from the title page before citing. |
| metzger-canon | Metzger, Bruce M. | *The Canon of the New Testament: Its Origin, Development, and Significance* | Oxford University Press | 1997 | 9780198269540 | The catalog date is a 1997 printing; the work first appeared from Clarendon Press in 1987. |
| metzger-text | Metzger, Bruce M., and Bart D. Ehrman | *The Text of the New Testament: Its Transmission, Corruption, and Restoration* | Oxford University Press | 2005 | 9780195161229 | 4th edition (2005), Metzger and Ehrman. Catalog record lists Metzger only; co-author confirmed by blind review. |
| tov-tc | Tov, Emanuel | *Textual Criticism of the Hebrew Bible* | Fortress Press | 2011 | 9780800696641 | Edition and exact print date not confirmed by the catalog record. |
| fee-stuart | Fee, Gordon D., and Douglas Stuart | *How to Read the Bible for All Its Worth*, 4th ed. | Zondervan | 2014 | 9780310517832 |  |
| thiselton-hermeneutics | Thiselton, Anthony C. | *Hermeneutics: An Introduction* | Eerdmans | 2009 | 9780802864109 |  |
| ware-orthodox | Ware, Kallistos | *The Orthodox Church* | Penguin | 1993 | 9780140146561 | Catalog lists the author as Kallistos, Bishop of Diokleia (earlier Timothy Ware). |
| louth-eo | Louth, Andrew | *Introducing Eastern Orthodox Theology* | IVP Academic | 2013 | 9780830840458 | There is no chapter on the church as such; do not cite a chapter for ecclesiology. |
| bavinck-rd1 | Bavinck, Herman | *Reformed Dogmatics* | Baker Academic | 2003 | 9780801026553 | Four volumes, edited by John Bolt, volume 1 shown (Prolegomena). Other volumes not yet verified. |
| erickson-ct | Erickson, Millard J. | *Christian Theology* | Baker Academic | 2013 | 9780801036439 | Edition statement not confirmed by the catalog record. |
| book-of-concord | Kolb, Robert, and Timothy J. Wengert, eds. | *The Book of Concord: The Confessions of the Evangelical Lutheran Church* | Fortress Press | 2000 | 9780800627409 | Catalog lists the church body as author; editors are from the title page and should be confirmed when cited. |
| calvin-inst-wjk | Calvin, John | *Institutes of the Christian Religion* | Westminster John Knox Press | 2001 | 9780664220280 | Editor and translator not confirmed by the catalog record; confirm before citing. |
| gonzalez-sc1 | González, Justo L. | *The Story of Christianity, vol. 1* | HarperOne | 2010 | 9780061855887 | Catalog subtitle: The Early Church to the Reformation. |
| chadwick-early | Chadwick, Henry | *The Early Church* | Penguin | 1993 | 9780140231991 | Volume 1 of the Penguin History of the Church. |
| chc1 | Mitchell, Margaret M., and Frances M. Young, eds. | *Origins to Constantine* | Cambridge University Press | 2006 | 9780521812399 | Volume 1 of The Cambridge History of Christianity. Other volumes not yet verified. |
| macculloch-history | MacCulloch, Diarmaid | *A History of Christianity* | Allen Lane | 2009 | 9780713998696 | UK edition. The US edition is titled Christianity: The First Three Thousand Years (Viking). Page numbers differ between editions, so say which one is cited. |
| gonzalez-sc2 | González, Justo L. | *The Story of Christianity, vol. 2* | HarperOne | 2010 | 9780061855894 | Catalog subtitle: The Reformation to the Present Day. |
| macculloch-reformation | MacCulloch, Diarmaid | *Reformation: Europe's House Divided, 1490-1700* | Allen Lane | 2003 | 9780713993707 | UK edition. The US edition has a different title (The Reformation: A History, Viking, 2004), and page numbers differ. |
| janz-reformation-reader | Janz, Denis R., ed. | *A Reformation Reader: Primary Texts with Introductions* | Fortress Press | 2002 | 9780800634735 | Edition not confirmed by the catalog record; a revised edition appeared later. |
| bebbington-evangelicalism | Bebbington, D. W. | *Evangelicalism in Modern Britain: A History from the 1730s to the 1980s* | Routledge | 1993 | 9780415104647 | The book first appeared in 1989; the catalog date is a 1993 printing. Source of the four-mark description of evangelicalism often called the Bebbington quadrilateral. |
| jenkins-next-christendom | Jenkins, Philip | *The Next Christendom: The Coming of Global Christianity* | Oxford University Press | 2011 | 9780199767465 | The 2011 edition is the third; confirm from the title page before citing an edition. |
| hastings-africa | Hastings, Adrian | *The Church in Africa, 1450-1950* | Oxford University Press | 1996 | 9780198263999 | Oxford History of the Christian Church. |
| sanneh-disciples | Sanneh, Lamin | *Disciples of All Nations: Pillars of World Christianity* | Oxford University Press | 2007 | 9780195189605 | Catalog record lists a 2007 date; a 2008 paperback also exists, so confirm before citing a year. |
| baden-composition | Baden, Joel S. | *The Composition of the Pentateuch: Renewing the Documentary Hypothesis* | Yale University Press | 2012 | 9780300152630 | Anchor Yale Reference Library. Argues for a revised documentary hypothesis. |
| ska-pentateuch | Ska, Jean Louis | *Introduction to Reading the Pentateuch* | Eisenbrauns | 2006 | 9781575061221 | A Catholic scholar's survey of the book and of the history of its study. |
| jewish-study-bible | Berlin, Adele, and Marc Zvi Brettler, eds. | *The Jewish Study Bible* | Oxford University Press | 2014 | 9780199978465 | Second edition (Jewish Publication Society Tanakh translation, with essays and notes); the catalog record does not state the edition. |
| alter-poetry | Alter, Robert | *The Art of Biblical Poetry* | Basic Books | 2011 | 9780465022564 | Revised edition of a book first published in 1985; the catalog record does not state the edition, so confirm from the title page before citing it. |
| kugel-poetry | Kugel, James L. | *The Idea of Biblical Poetry: Parallelism and Its History* | Johns Hopkins University Press | 1998 | 9780801859441 | A reprint of the 1981 Yale University Press edition. |
| crenshaw-wisdom | Crenshaw, James L. | *Old Testament Wisdom: An Introduction* | Westminster John Knox Press | 1998 | 9780664254629 | The catalog record gives 1998 (a revised and enlarged edition of a book first published in 1981); a later edition exists, so confirm from the title page before citing an edition. |
| blenkinsopp-prophecy | Blenkinsopp, Joseph | *A History of Prophecy in Israel* | Westminster John Knox Press | 1996 | 9780664256395 | Revised and enlarged edition of a book first published in 1983; confirm the edition from the title page. |
| sweeney-prophetic | Sweeney, Marvin A. | *The Prophetic Literature* | Abingdon Press | 2005 | 9780687008445 | Interpreting Biblical Texts series. |
| heschel-prophets | Heschel, Abraham J. | *The Prophets* | Perennial | 2001 | 9780060936990 | A reprint of a work first published in 1962 (Harper & Row); the catalog date is the 2001 Perennial printing. |
| harrington-apocrypha | Harrington, Daniel J. | *Invitation to the Apocrypha* | Eerdmans | 1999 | 9780802846334 | A Catholic scholar's introduction to the books. |
| desilva-apocrypha | deSilva, David A. | *Introducing the Apocrypha: Message, Context, and Significance* | Baker Academic | 2018 | 9780801097416 | Catalog record gives 2018; the book is commonly cited as the second edition, so confirm from the title page. |
| nickelsburg-jewish-lit | Nickelsburg, George W. E. | *Jewish Literature between the Bible and the Mishnah: A Literary and Historical Introduction* | Fortress Press | 2005 | 9780800637798 | Described in the catalog as a 2005 printing of a work first published in 1981; confirm the edition from the title page. |
| dunn-paul | Dunn, James D. G. | *The Theology of Paul the Apostle* | Eerdmans | 1998 | 9780802838445 | Also published by T&T Clark in 1998. |
| sanders-ppj | Sanders, E. P. | *Paul and Palestinian Judaism* | 1517 Media | 2017 | 9781506438450 | The 40th anniversary edition, published under the Fortress Press imprint of 1517 Media; the book first appeared in 1977. |
| fredriksen-paul | Fredriksen, Paula | *Paul: The Pagans' Apostle* | Yale University Press | 2018 | 9780300231366 | The catalog record gives 2018 (the paperback); the book first appeared in 2017. |
| meyendorff-imperial | Meyendorff, John | *Imperial Unity and Christian Divisions: The Church 450-680 A.D.* | St. Vladimir's Seminary Press | 1989 | 9780881410563 | Volume 2 of The Church in History, an Orthodox survey of the church from Chalcedon to the seventh century. Catalog may list 1988; confirm the year from the title page before citing a year. |
| davis-councils | Davis, Leo Donald | *The First Seven Ecumenical Councils (325-787): Their History and Theology* | Liturgical Press | 1990 | 9780814656167 | A Catholic survey of each council's history and theology. |
| frend-monophysite | Frend, W. H. C. | *The Rise of the Monophysite Movement* | Cambridge University Press | 1979 | 9780521081306 | The catalog record gives 1979 (a reissue); the book first appeared from Cambridge University Press in 1972. Chapters trace the movement from Chalcedon to the sixth century. |
| omalley-vatican2 | O'Malley, John W. | *What Happened at Vatican II* | Belknap Press of Harvard University Press | 2008 | 9780674031692 | A history of the Second Vatican Council by a Catholic historian. |
| levenson-sinai | Levenson, Jon D. | *Sinai and Zion: An Entry into the Jewish Bible* | Harper & Row | 1987 | 9780062548283 | A Jewish scholar's study of the covenant themes of Sinai and Zion; first published in 1985, so confirm the edition from the title page. |
| dumbrell-covenant | Dumbrell, William J. | *Covenant and Creation: A Theology of the Old Testament Covenants* | Wipf & Stock | 2009 | 9781608992386 | A reprint of a work first published in 1984; an evangelical treatment of the Old Testament covenants. |
| moffett-asia1 | Moffett, Samuel Hugh | *A History of Christianity in Asia, vol. 1: Beginnings to 1500* | Orbis Books | 1998 | 9781570751622 | Second edition of volume 1; the catalog record does not state the edition, so confirm from the title page before citing it. |
| binns-orthodox | Binns, John | *An Introduction to the Christian Orthodox Churches* | Cambridge University Press | 2002 | 9780521667388 | Covers the Eastern and Oriental Orthodox churches. |
| duffy-altars | Duffy, Eamon | *The Stripping of the Altars: Traditional Religion in England, c. 1400-c. 1580* | Yale University Press | 1992 | 9780300060768 | Argues that late medieval English religion was vigorous and that the Reformation was imposed against considerable resistance; a revisionist work. |
| haigh-english | Haigh, Christopher | *English Reformations: Religion, Politics, and Society under the Tudors* | Clarendon Press | 1993 | 9780198221623 | A revisionist account that stresses the slow and uneven pace of the English Reformation. |
| sykes-anglicanism | Sykes, Stephen, John Booty, and Jonathan Knight, eds. | *The Study of Anglicanism, rev. ed.* | SPCK/Fortress Press | 1998 | 9780281051755 | A standard multi-author introduction to Anglican history, theology and worship. |
| avis-anglicanism | Avis, Paul | *Anglicanism and the Christian Church: Theological Resources in Historical Perspective* | Bloomsbury Publishing Plc | 2002 | 9780567020345 | The catalog lists Bloomsbury Publishing Plc (the successor of the T&T Clark imprint) and the 2002 printing; the work first appeared in 1989. Confirm the edition from the title page before citing it. |
| cummings-bcp | Cummings, Brian, ed. | *The Book of Common Prayer: The Texts of 1549, 1559, and 1662* | Oxford University Press | 2011 | 9780199207176 | Catalog lists the Church of England as author; the editor is from the title page. |
| lohse-luther | Lohse, Bernhard | *Martin Luther's Theology: Its Historical and Systematic Development* | Fortress Press | 1999 | 9780800630911 | Translated by Roy A. Harrisville; first published in German in 1995. |
| kolb-luther | Kolb, Robert | *Martin Luther: Confessor of the Faith* | Oxford University Press | 2009 | 9780199208937 |  |
| gritsch-lutheranism | Gritsch, Eric W. | *A History of Lutheranism* | Augsburg Fortress | 2002 | 9780800634728 |  |
| lindberg-european | Lindberg, Carter | *The European Reformations* | Wiley-Blackwell | 2010 | 9781405180672 | Catalog record gives 2010; it is a later edition of a work first published in 1996. |
| gordon-calvin | Gordon, Bruce | *Calvin* | Yale University Press | 2009 | 9780300120769 |  |
| gordon-swiss | Gordon, Bruce | *The Swiss Reformation* | Manchester University Press | 2002 | 9780719051180 |  |
| benedict-purely | Benedict, Philip | *Christ's Churches Purely Reformed: A Social History of Calvinism* | Yale University Press | 2002 | 9780300088120 |  |
| potter-zwingli | Potter, G. R. | *Zwingli* | Cambridge University Press | 1976 | 9780521209397 |  |
| muller-after-calvin | Muller, Richard A. | *After Calvin: Studies in the Development of a Theological Tradition* | Oxford University Press | 2003 | 9780195157017 |  |
| sachs-anglicanism | Sachs, William L. | *The Transformation of Anglicanism: From State Church to Global Communion* | Cambridge University Press | 2002 | 9780521526616 | Catalog record gives the 2002 paperback printing; the work first appeared in 1993. |
| williams-radical | Williams, George Huntston | *The Radical Reformation* | Truman State University Press | 2000 | 9780943549835 | Third edition (2000) of a work first published by Westminster Press in 1962; the standard survey of the whole radical Reformation. |
| snyder-anabaptist | Snyder, C. Arnold | *Anabaptist History and Theology: An Introduction* | Pandora Press | 1995 | 9780969876212 |  |
| goertz-anabaptists | Goertz, Hans-Jürgen | *The Anabaptists* | Routledge | 1996 | 9780415082389 |  |
| roth-stayer-companion | Roth, John D., and James M. Stayer, eds. | *A Companion to Anabaptism and Spiritualism, 1521-1700* | Brill | 2006 | 9789004154025 | Catalog date 2006; the book is often cited as 2007. |
| mcbeth-baptist | McBeth, H. Leon | *The Baptist Heritage: Four Centuries of Baptist Witness* | B&H Publishing Group | 1987 | 9781433671029 | First published by Broadman Press (Nashville), 1987; the catalog record is a later B&H printing. Confirm edition before citing beyond the work. |
| leonard-baptist-ways | Leonard, Bill J. | *Baptist Ways: A History* | Judson Press | 2003 | 9780817012311 |  |
| lumpkin-baptist-confessions | Lumpkin, William L. | *Baptist Confessions of Faith* | Judson Press | 1969 | 9780817000165 | Revised edition (1969); first published 1959. |
| heitzenrater-wesley | Heitzenrater, Richard P. | *Wesley and the People Called Methodists* | Abingdon Press | 2013 | 9781426765537 | Second edition (2013); first published 1995. |
| collins-wesley | Collins, Kenneth J. | *The Theology of John Wesley: Holy Love and the Way of Salvation* | Abingdon Press | 2007 | 9780687646333 |  |
| rack-enthusiast | Rack, Henry D. | *Reasonable Enthusiast: John Wesley and the Rise of Methodism* | Trinity Press International | 1989 | 9780334013785 | Trinity Press International 1989 printing; Epworth Press (London) published the work in the same period. Confirm edition before citing beyond the work. |
| oxford-methodist | Abraham, William J., and James E. Kirby, eds. | *The Oxford Handbook of Methodist Studies* | Oxford University Press | 2009 | 9780199212996 |  |
| anderson-pentecostalism | Anderson, Allan | *An Introduction to Pentecostalism: Global Charismatic Christianity* | Cambridge University Press | 2004 | 9780521825733 | First edition (2004); a second edition appeared in 2013. |
| synan-holiness-pentecostal | Synan, Vinson | *The Holiness-Pentecostal Tradition: Charismatic Movements in the Twentieth Century* | Eerdmans | 1997 | 9780802841032 |  |
| wacker-heaven-below | Wacker, Grant | *Heaven Below: Early Pentecostals and American Culture* | Harvard University Press | 2001 | 9780674004993 |  |
| cox-fire | Cox, Harvey | *Fire from Heaven: The Rise of Pentecostal Spirituality and the Reshaping of Religion in the Twenty-first Century* | Addison-Wesley | 1995 | 9780201626568 |  |
| hollenweger-pentecostalism | Hollenweger, Walter J. | *Pentecostalism: Origins and Developments Worldwide* | Hendrickson | 1997 | 9780943575360 |  |
| hughes-reviving | Hughes, Richard T. | *Reviving the Ancient Faith: The Story of Churches of Christ in America* | Eerdmans | 1996 | 9780802840868 | A history of the Churches of Christ within the wider Stone-Campbell movement. |
| hatch-democratization | Hatch, Nathan O. | *The Democratization of American Christianity* | Yale University Press | 1989 | 9780300044706 |  |
| foster-encyclopedia-sc | Foster, Douglas A., et al., eds. | *The Encyclopedia of the Stone-Campbell Movement* | Eerdmans | 2004 | 9780802838988 | Covers the Christian Church (Disciples of Christ), the Christian Churches/Churches of Christ, and the Churches of Christ. |
| shipps-mormonism | Shipps, Jan | *Mormonism: The Story of a New Religious Tradition* | University of Illinois Press | 1985 | 9780252011597 |  |
| penton-apocalypse | Penton, M. James | *Apocalypse Delayed: The Story of Jehovah's Witnesses* | University of Toronto Press | 1985 | 9780802025401 | First edition; later editions exist. Confirm the edition from the title page before citing. |
| bushman-joseph-smith | Bushman, Richard Lyman | *Joseph Smith: Rough Stone Rolling* | Alfred A. Knopf | 2006 | 9781400042708 | The catalog date is a printing; the work first appeared in 2005. |
| fitzmyer-acts | Fitzmyer, Joseph A. | *The Acts of the Apostles: A New Translation with Introduction and Commentary* | Doubleday | 1998 | 9780385490207 | Anchor Bible, vol. 31. |
| johnson-acts | Johnson, Luke Timothy | *The Acts of the Apostles* | Liturgical Press | 2006 | 9780814659687 | Sacra Pagina series, vol. 5; first published in 1992. The catalog record is for a later printing. |
| keener-acts1 | Keener, Craig S. | *Acts: An Exegetical Commentary, vol. 1: Introduction and 1:1-2:47* | Baker Academic | 2012 | 9780801048364 | First of four volumes (2012-2015). Other volumes not verified. |
| hemer-acts | Hemer, Colin J. | *The Book of Acts in the Setting of Hellenistic History* | J. C. B. Mohr (Paul Siebeck) | 1989 | 9783161454516 | Edited by Conrad H. Gempf. |
| wright-paul | Wright, N. T. | *Paul: A Biography* | HarperCollins Publishers | 2018 | 9780062198273 | The catalog record names HarperCollins Publishers; the book appeared under the HarperOne imprint. |
| stendahl-paul | Stendahl, Krister | *Paul Among Jews and Gentiles, and Other Essays* | Fortress Press | 1976 | 9780800612245 |  |
| barclay-gift | Barclay, John M. G. | *Paul and the Gift* | Eerdmans | 2015 | 9780802868893 |  |
| brown-augustine | Brown, Peter | *Augustine of Hippo: A Biography* | Faber and Faber | 2000 | 9780571204953 | New edition with an epilogue; first published in 1967. The University of California Press issued the same edition in the United States. |
| chadwick-augustine | Chadwick, Henry | *Augustine: A Very Short Introduction* | Oxford University Press | 2001 | 9780192854520 |  |
| fitzgerald-augustine | Fitzgerald, Allan D., and John C. Cavadini, eds. | *Augustine through the Ages: An Encyclopedia* | Eerdmans | 1999 | 9780802838438 |  |
| oberman-luther | Oberman, Heiko A. | *Luther: Man between God and the Devil* | Yale University Press | 1989 | 9780300037944 | Translated by Eileen Walliser-Schwarzbart. |
| brecht-luther1 | Brecht, Martin | *Martin Luther, vol. 1: His Road to Reformation, 1483-1521* | Fortress Press | 1985 | 9780800624637 | First of three volumes (1985-1993), translated by James L. Schaaf. Other volumes not verified. |
| allison-baker-dict | Allison, Gregg R. | *The Baker Compact Dictionary of Theological Terms* | Baker Books | 2016 | 9781493404858 | Used to check glossary definitions. |
| holman-concise-dict | Holman Bible Staff | *Holman Concise Bible Dictionary* | Holman Reference | 2011 | 9780805495485 | Used to check glossary definitions. The book states copyright dates of 1997, 2001, and 2010 and B&H Publishing Group; the catalog record for this printing names Holman Reference. |
| hahn-catholic-dict | Hahn, Scott | *Catholic Bible Dictionary* | Doubleday | 2009 | 9780385512299 | Used to check glossary definitions. |

## Online texts and documents

| ID | Author | Title | Link | Notes |
|---|---|---|---|---|
| schaff-creeds | Schaff, Philip | The Creeds of Christendom, vol. 1 (Christian Classics Ethereal Library) | https://www.ccel.org/ccel/schaff/creeds1.html | Public-domain text of a nineteenth-century work; use it for the text of the creeds, not for current scholarship. |
| schaff-hcc | Schaff, Philip | History of the Christian Church, vol. 1 (Christian Classics Ethereal Library) | https://www.ccel.org/ccel/schaff/hcc1.html | Public-domain nineteenth-century history; dated, so do not use it for current scholarly consensus. |
| anf1 | Roberts, Alexander, and James Donaldson, eds. | Ante-Nicene Fathers, vol. 1 (Christian Classics Ethereal Library) | https://www.ccel.org/ccel/schaff/anf01.html | Public-domain English translations of early Christian writers. |
| calvin-inst-ccel | Calvin, John | Institutes of the Christian Religion (Christian Classics Ethereal Library) | https://www.ccel.org/ccel/calvin/institutes.html | Translator is not confirmed here; check the page before citing. |
| aquinas-summa | Aquinas, Thomas | Summa Theologica (Christian Classics Ethereal Library) | https://www.ccel.org/ccel/aquinas/summa.html | English translation of the Fathers of the English Dominican Province is the usual public-domain text; confirm on the page. |
| unitatis-redintegratio | Second Vatican Council | Unitatis Redintegratio (Decree on Ecumenism, 1964) | https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_decree_19641121_unitatis-redintegratio_en.html | Section numbers checked earlier: Eastern churches are 14-18; churches of the West and the Reformation are 19-23. |
| dei-verbum | Second Vatican Council | Dei Verbum (Dogmatic Constitution on Divine Revelation, 1965) | https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651118_dei-verbum_en.html |  |
| ccc | Catholic Church | Catechism of the Catholic Church | https://www.vatican.va/archive/ENG0015/_INDEX.HTM |  |
| bsb | Berean Bible | Berean Standard Bible (public domain) | https://berean.bible/ | Quote Scripture only through the Bible connector set to BSB. The website refuses scripted requests, so the link is not checked automatically. |
| anselm-proslogium | Anselm of Canterbury | Proslogium (trans. Sidney Norton Deane; Fordham Internet Medieval Sourcebook) | https://www.fordham.edu/halsall/basis/anselm-proslogium.asp | Preface read in full: Anselm says the work was first titled Faith Seeking Understanding. Quote the translator's wording, not the page's editorial summary line. |
| rufinus-creed | Rufinus of Aquileia | A Commentary on the Apostles' Creed (Nicene and Post-Nicene Fathers, 2nd series, vol. 3; Christian Classics Ethereal Library) | https://ccel.org/ccel/schaff/npnf203.vi.html | Written about 400. Section 2 reports the tradition that the apostles each contributed to the creed; the report is the source of the legend, not evidence for it. The page check proves only that the volume page loads; the wording of section 2 was read through the Christian Open Library. |
| athanasius-incarnation | Athanasius of Alexandria | On the Incarnation of the Word (Nicene and Post-Nicene Fathers, 2nd series, vol. 4; Christian Classics Ethereal Library) | https://ccel.org/ccel/schaff/npnf204.vii.html | Public-domain English translation (1892). The page check proves only that the volume page loads; the quoted sentence was checked word for word with the Christian Open Library. |
| gregory-letter101 | Gregory of Nazianzus | Letter 101, to Cledonius (Nicene and Post-Nicene Fathers, 2nd series, vol. 7; Christian Classics Ethereal Library) | https://ccel.org/ccel/schaff/npnf207.iv.html | Public-domain English translation (1893). The page check proves only that the volume page loads; the quoted sentence was checked word for word with the Christian Open Library. |
| percival-councils | Percival, Henry R., ed. | The Seven Ecumenical Councils of the Undivided Church (Nicene and Post-Nicene Fathers, 2nd series, vol. 14; Christian Classics Ethereal Library) | https://ccel.org/ccel/schaff/npnf214.vii.html | Public-domain English translations of the council documents with nineteenth-century notes; use for what the councils said, not for current scholarship. |
| trent-waterworth | Council of Trent | The Canons and Decrees of the Sacred and Ecumenical Council of Trent (trans. J. Waterworth, 1848; Internet Archive) | https://archive.org/details/TheCanonsAndDecrees | Nineteenth-century English translation, scanned text. Fourth session (8 April 1546) on Scripture and traditions and sixth session on justification were read through the Christian Open Library; the page check proves only that the scan page loads. Use it for what the council decreed, not for current scholarship. |
| athanasius-letter39 | Athanasius of Alexandria | Festal Letter 39, for 367 (Nicene and Post-Nicene Fathers, 2nd series, vol. 4; Christian Classics Ethereal Library) | https://ccel.org/ccel/schaff/npnf204.xxv.html | Public-domain English translation (1892). Section 7 lists books outside the canon that the Fathers appointed to be read by those newly joining the church. The page check proves only that the volume page loads; the wording of section 7 was checked with the Christian Open Library. |
| jerome-prefaces | Jerome | Prefaces to the books of the Vulgate (Nicene and Post-Nicene Fathers, 2nd series, vol. 6; Christian Classics Ethereal Library) | https://ccel.org/ccel/schaff/npnf206.vii.html | Public-domain English translation (1892). The Preface to Samuel and Kings (the 'helmeted' preface) and the Preface to the books of Solomon were read through the Christian Open Library. The page check proves only that the volume page loads. |
| lumen-gentium | Second Vatican Council | Lumen Gentium (Dogmatic Constitution on the Church, 1964) | https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19641121_lumen-gentium_en.html |  |
| schaff-creeds3 | Schaff, Philip | The Creeds of Christendom, vol. 3 (Christian Classics Ethereal Library) | https://www.ccel.org/ccel/schaff/creeds3.html | Public-domain nineteenth-century collection of Protestant confessions (Lutheran, Reformed, Anglican); use it for the texts, not for current scholarship. |
| wesley-sermons | Wesley, John | Sermons on Several Occasions (Christian Classics Ethereal Library) | https://www.ccel.org/ccel/wesley/sermons.html | Public-domain edition of Wesley's published sermons; use it for Wesley's own words, not for current scholarship. The page check only proves the CCEL work page loads. |
| wesley-journal | Wesley, John | The Journal of John Wesley (Christian Classics Ethereal Library) | https://www.ccel.org/ccel/wesley/journal.html | Public-domain edition of Wesley's journal. Quotations used in articles were checked word for word with the Christian Open Library. The page check only proves the CCEL work page loads. |
| augustine-confessions-ccel | Schaff, Philip, ed. | The Confessions and Letters of St. Augustine (Nicene and Post-Nicene Fathers, 1st series, vol. 1; Christian Classics Ethereal Library) | https://www.ccel.org/ccel/schaff/npnf101.html | Public-domain English translation; use for what Augustine wrote, not for current scholarship. |
| augustine-cityofgod-ccel | Schaff, Philip, ed. | St. Augustine's City of God and Christian Doctrine (Nicene and Post-Nicene Fathers, 1st series, vol. 2; Christian Classics Ethereal Library) | https://www.ccel.org/ccel/schaff/npnf102.html | Public-domain English translation; use for what Augustine wrote, not for current scholarship. |
| augustine-antipelagian-ccel | Schaff, Philip, ed. | St. Augustine: Anti-Pelagian Writings (Nicene and Post-Nicene Fathers, 1st series, vol. 5; Christian Classics Ethereal Library) | https://www.ccel.org/ccel/schaff/npnf105.html | Public-domain English translation; use for what Augustine wrote, not for current scholarship. |
