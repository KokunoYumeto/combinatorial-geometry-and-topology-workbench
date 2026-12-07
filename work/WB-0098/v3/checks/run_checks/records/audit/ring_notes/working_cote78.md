# Original audit working notes: cote78
Checker GPT-6 Astra Pro, date2026-12-02. Separate reasoning effort not exposed.

## K78-01 scans002–016
- Scans3–6 regularity=unique affine extension of combinatorialsymmetries, unimodularityadditional, properness geometricincidenceequalscombinatorialincidence. Don't equate these definitions without arguments. Three consecutive vertices noncollinear ensures affine uniqueness overfield; overring require an affinebasis/unimodulardeterminant, notmerepointdistinctness.
- Scans3,8 inversegeneratorpair must have2elements; n1,2 excluded. Roots-of-unity moduloinversion parameterlist must removeorder2aswellasidentity. Correct directcheck.
- Scans4–5 exception2p incharp andproperness arepromisedclassification, notprovedthere. Char2 square islaterrecognized, so historicalwordingneedsparitycare.
- Scans7–9 realmodelsprimitiveζ andζ^-1 same; classificationpromisednotderivedlocally. Complexificationofmultiplicationz has eigenvaluesz,barz, notz,z^-1exceptunitcircle. Realz2 counterexampledecisive. Coefficientfourvertices=1+ζ+ζ^-1 asclaimed.
- Scans10 canceleddeterminantpolarization mayberank2traceidentity but connectiontopolygonsnotstated; routealgebraicforms, don'tforcecontext.
- Scans11–12 frames aretorsorD_n, pinningkillsaut andmakessameisomclassaftervaryingpinwhengrouptransitive. Thisisstandardcombinatorialproof alln≥3, notjustn5test. ExplicitformulaE(Π),verticesfromn,alpha asked.
- Scans13–14 cyclicsubgroupandvertexorbitdoesNOTrecoverchoseninversegeneratorpair. OnC5 step1vs2sameD10subgroup butdifferentstarorder; fullcyclicnormalizerAGL1(F5) has20andisadifferentobject.
- Scans15–16 admissibilityconditionssufficiencygivenorbitstability plusvertexreflection andspanning. UniquevertexreflectionholdswithinD_n action, distinctfromtrivialframestabilizer. Cardinalityisnotgroup; repaircardΓ0≃Z/n tooneofcardn/orgroupiso, dependingintendedstatement.

## K78-02 scans017–031
- Scans17–22 admissiblerepresentation+fixedpin withthreeconsecutiveindependentvertices; secondreflection/distinctmirrors explicitlyconditional. Homothetyvsparalleltranslationcentralizerclassification usesgeometricconditions; algebraicgroupoverarbitrarybasenotestablishedbyfieldargument. Torsorfreedom/transitivitygiveuniqueness/isomorphismseparately.
- Scans23–25 droppingfaithfulness yields smallerperiodquotientpolygon; exponentgeneratingkernelandnumberofcoveringsheets arecomplementarydivisors andnotationvaries. Ifperiodm|n, kernelrotation=<u^m>, sheetcountn/m. Do notquotemisindexed d formula.
- Scans26–27 nonfaithfulspecialfibers motivatingintegralmodels areanticipatoryremarkswithoutprecisebase; laterfiberanalysisisneeded.
- Scan28 divisorcheck mustincludeALLproperdivisors thatcouldbeperiods≥3. Checkingonlyd≤n/3 missesdoublecover: order3affinerotation satisfiesn6 butwouldpassvacantintervaltest. ModelR2Q²matricesgiveorbittriangleaffinedet3andorder3; directmultiplicationcanverify. n9testis3,not9. Claimautomaticfaithfulness3≤n≤8 falsefor6,8.
- Scans29–31 abstractpolygon equivariantvertexmap plusspanning givesaffineactionencoding; degenerate/unfaithfulmaps allowedifnotexcluded, infinitecasehasnostrictperiodrelation. Distinguishabstractreferencevertexi0fromimage s0.

## K78-03 scans032–046
- Scans32–34 intrinsicrealization reliesonrigidityalreadyannounced; mapverticesstillagenda. Infinitecyclictorsor powerr transitiveiff r=±1; finiteiff gcd(r,n)=1. Propositionnecessityof'fini' missesinfinite±1.
- Scans34–37 staroperation unitpowerspreservesD_nasnormalizerofUNORDEREDgeneratorpair; fullcyclicnormalizerlaterbigger. Compositionr*s straightforward; orientationremovessignquotient.
- Scans37–40 isomorphismunderstar andarbitrarypowergeometricdegeneration explicitlyquestions; finitewildp and2p exceptionalstatements needpreciseclassification. Dihedralrelation mustσuσ=u^-1; sourceu onrightwrongunderusualdefinition.
- Scans41–42 quasi-polygon cyclictorsorforgetsgenerator. Automorphismextension C_n⋊(Z/n)^× splitsafterchoosingpoint; distinguishedsignedsubgroupuses±1. OverSpecZ/n 'affineline' should mean rankone module torsor / locallyfree rankone; finite-setclassificationrequirescategoryconventions, notaffineplaneovercoefficientfield.
- Scan43 φ(n)=2 exactlyn3,4,6; numericcheckcorrect. Geometryuniqueness ofcyclictranslations isnotimpliedbycombinatorialnormalizer.
- Scans44–45 fullnormalizerC8counterexample fromnotes valid: t(x)=x+1,v(x)=5x+1 generate distinctregularcyclic8subgroups. v²=x+6,v4=x+4; H=Hol(C8)order32normalizes<v> since translationconjugatesv tov5 andoddmultiplierssendv tooddpowers. Thus bothnormalizersH. No brute-forceneededforindependentverification. Thisanswerspurelycombinatorialfullgroupquestion, notplanarrealizability.
- Scans45–46 normalizerinvertingrotationandfixingorbitpoint conditioncanencodevertexreflection; geometricclassification asserted withcanceledreciprocalargument, andexactgeometricautgroup alternatives lackcriterionhere. Finalquestionunfinished,don'tinventobject.

## K78-04 scans047–060
- Scans47–49 SRnS descentgerbe/primefieldcanonicalobject andintegralmodels: explicitquestionsandhopes. DisplayedbasesZ[1/n],Z foroddprimeor4,Z[1/2]fortwiceoddprime. Onlycasea calledobvious; casesb,c questionedagain49 andattemptcanceled. ThisisanUNPINNEDvertexconfigurationdescenttask, distinctfrompinnedalpha coefficientmoduli115–117; correspondenceofbaseringsdoesnotproveequivalenceofproblems.
- Scan48 exchange2x2matrixdet−1:belongsGL2Z,notSL2Z. Obstructionpurelyliteral; nochangeofmatrixneeded. Claimedgroup-torsorfiberedcategoryneedsautschemecalculationanddescent, notjustdisplayedmodel.
- Scans51–53 incidencefaithfulness reverseimplication andinjectivityclaims needcombinatorialminimalpolygonandrankassumptions. Recoveredmetricuptoscalecanbedegenerate; notsameaspositive-definiteEuclideanmetricoverarbitraryfields.
- Scans55–57 contours equivalentadmissibleD_inftyflagsets: quotienttwofreeinvolutionsrecoversvertices/edges; connected⇔transitive. Needextraconditiontoavoidmonogon. Stabilizerswithoutreflectionsaretranslation subgroupsnZ or0; reflectionconjugacyclasses parityfollowsσ_m(x)=m−x, translationsconjugateby2r. Alln proofstraightforward.
- Scans58–60 finitepolygonflagautomorphism2n andorientation2 canbeprovedbypropagatingoneflagalongcycle; disjointunionsgiveproduct2^components. Finiteenumerations2–5arecontrolsnotfullproof. Digontwoverticeshavettwodistinctcommonedges, hence nojoininincidenceposet; additionaljoinaxiomexcludesit. Monogon/digonconventionsshouldbespecified.
- Scan56 vs58 σu/uσ orderdifferentforn≥3; mayberechosenreflection ratherthanmistake. Do notmixgeneratorconventionsacrosssectionwithoutexplicitdictionary.

## K78-05 scans061–074
- Scans61–62 orientation kernel and cyclic-torsor reconstruction are standard dihedral combinatorics. Reversal exchanges the two generators for n>=3. Recover edges as unordered pairs {s,u s}, with incidence membership; then each vertex and edge has two flags, and the original flag action is recovered. Written S×R should be S×A.
- Scans63–66 eigenline classification assumes algebraically closed field and n invertible. Barycenter origin uses1/n; repeated eigenvalue excluded because a finite semisimple determinant-one plane rotation with scalar eigenvalue±1 has order≤2. Wild cases require separate affine analysis.
- Scans66–68 invariant ring k[xy,x^n+y^n] includes diagonal monomials (xy)^a omitted from proposed orbit-sum basis. Over arbitrary base the group SCHEME mu_n semidirect inversion has weight coaction and symmetric polynomial proof, without requiring n or2 units; a single chosen root of unity with nonprimitive fibers does not give the same assertion. Infinite order on every fiber makes each1−zeta^m a unit, so eliminates all nonzero weights even over nonreduced rings.
- Scans68–69 side quadratic value2−alpha correct. Rescaling to sidevalue1 requires unit2−alpha overrings; mere nonzero suffices onlyoverfield. Circumscribed conic uniqueness n>=5 follows Laurent polynomial degree≤4 after multiplying by t²; five distinct field roots forcezero. It cannot be cited overrings using only pointwise distinct parameters without unit Vandermonde differences.
- Scans70–71 weaker rotation-only orbit construction does not automatically imply incidence properness; explicitly asks tocheck edge hasnoothervertices. Metric preservation alone versus orientation-preserving rotations is leftopen; determinant−1 finite cyclic actions can be involutions, but three-vertex orbit/spanning constrainswhatactuallyoccurs.
- Scan72 weight-d module over k[U,V,W]/(UV−W^n) generated x^d,y^(n−d); both relations V X=W^d Y and U Y=W^(n−d)X follow by exponents. Companion relation is a note-model observation. Route invariant/weight modules to invariant-theory extension, not needed for periodmoduli.
- Scans73–74 rotation-weight coincidences n3,4; stablepencil notsameas individuallyrelativeinvariant conics. For n4,char!=2 under tameassumption, reflection eigenlines x²±y²; generalax²+by² isnotitselfrelativeinvariant. Bothxy−1 andx²−y² containstandardfourvertices.

## K78-06 scans075–088
- Scans75–77 explicitly separate canonical-coordinate classification, finite-factorization, faithfulness and removalofpin. A solvedclosurecriterion alone doesnotcompleteallfour.
- Scans79–81 allvertexorbitaffinespanning ispossible; allverticesaffineindependent inplaneimpossiblewhen>3. Theinductivelyselectedthreeconsecutivevertices giveaffinebasisunderregularityconditions. Correct intendedstatementneedsprimarycontext.
- Scans82–84 full pinnedaffine involution family (alpha,beta) obeysalpha*beta=0,beta(beta+2)=0. Overfieldschar!=2 beta!=0forcesuniqueimproperbranch(0,−2). Overringsnilpotent/idempotentmixedsolutions exist; proper/unimodularbranchbeta0 is anactualrestriction, notautomaticclassificationallringobjects.
- Scans85–86 impropermapv(x,y)=(1−y,−x),v²=(x+1,y−1) hasorder2p overnonzeroringcharp; Hua42 alreadyproves. Exactorder doesnotbyitselfprovegeometricincidencereflectionproperties, but explicitstripegeometrydoes.
- Scans87–88 commonfixedpoint equation(2−alpha)x=1; finitecenteriff2−alphaunitoverrings, oralpha!=2overfield. Alpha0char2 generator may beaffinetranslationwhileprojectivepseudo-reflectionwithcenteratinfinity. Determinantone givesreciprocaleigenvalues evenrepeated.

## K78-07 scans089–102
- Scans89–96 doubleeigenvalue cases alpha±2: linearorder andaffineorder differ. Alpha0inF2affinemapcyclesallfourpointsorder4, linearpartswaporder2. Thus blanket p-order for positive repeatedroot failschar2; sourceexplicitlycomputes4 beforelaterordersummarydropsit.
- Scans97–99 invariantquadraticf_alpha=x²−x+y²−y−alpha xy; coefficientclassification needs two symmetryequations, notonlydirectinvariancecheck. Affineconic homogenization halfdiscriminant−(alpha+2); binarypolar determinant4−alpha²; differentdiscriminants answerdifferentquestions.
- Scan98 marginalexception readsalpha!=0,1 inshortnotes, buttrianglealpha−1 underconsistentnormalization; primaryink mustresolvepossiblemissingminus ratherthanpropagate1. Needdirectcheck oftranscription/doubt.
- Scans100–101 alpha−2 splitconic(x+y)(x+y−1), alpha2 oddcharparabola w=v². Acomponentline hasinfinitelymanyconicpoints, soblanketBézoutlinebound invalidwithoutnoncomponentcondition.
- Scans98,102 model's edge-restriction repair is correct: onedgep+t(q−p),quadric hasleadingcoefficientf0(q−p)=1 andzeros0,1, hence t(t−1). OverFIELDS itszeros are0,1, provesedgeincidenceevenonsplitconic. OverarbitraryR therecanbenontrivialidempotentt,so thisaloneisnotaglobalpoint-setincidenceproof; labeledselectedvertices andbasechangeconventionsneeded.
- Aubinletterdate1977notdateofsurroundingmathematics. Cancelednilpotentmatrix/signtrials notlivetheorems.

## K78-08 scans103–116
- Scans103–108 proofidentifiesfaithfulvertex/edge/actioncriteria andquotientperiod; sourceexplicitlylacksformalquotient-morphismgroundwork, notnecessarilydoubtsnumericordercorollary. Aperioddifference mustbe0<d<n; d0wouldinvalidatecriterion.
- Scans110–114 LaurentFpolynomials, Cassini/Bezoutandaffineiterateformula: useHua42.1 pp209–210aspriorall-ringproof. S0/Sigma0normalization differsbycontext; Sigma0=T0+T0=2,whilelaterseparateS0=1validcentral-binomialconvention.
- Scan111 missingT^-2 in1+T²+T4 identity; source113 endpointFn(alpha)=1 mustbe0 byproofandtriangle. Scan114 BezoutcoefficientmustFn−2−U Fn,notFn−2−U Fn−1; Hua42.2 alreadyrefuteslatter. Live/canceledmatrixentries cannotbecompletedfrommathexpectationandcalledtranscribed.
- Scans115–116 faithfulnessviaPsi undercharacteristicassumption andcoefficientringsareassertions/formulas, withprime/twiceprimecanceledworking. Mustdistinguishfrom47–49unpinning/descentquestions. SourceHua foliation shiftsbyone: Hua'page109' oftenPDFscan110; citebothwithcrosswalk.

## K78-09 scans117–130
- Scan117 n2poddprime ringinverts2; n4separatemodularringZwithalpha0 explicitlyassertedandfaithfuloverfields. Thisdirectlyprovideschar2squareexceptiontothe120summary, notnewdiscoveryalone.
- Scans118–120 cyclotomicreductionforn=p^r n',r>=1, p∤n': Phi_n modp=Phi_n'^(phi(p^r)); forr0exponent1 tautology. Rootorder n' controlsordinarycase n'>=3, double-rootcases requireaffinenilpotent analysis. Listedn'=1orderp mustreplaceby4whenp2; n'=2forcespodd andorder2p. Thisisthedecisivecorrectionforfaithfulmodulischeme.
- Scan121 rational/quadratic/cubictrace list is standardtotientdegreeclassification; 'p8' mustmeanprimepower/order8. Oddtotient n>=3 impossiblebyunitpairing±. Cubicminimaldegrees cannotbeconstructedbysquare-rootextensionsbydegree2powerargument.
- Scan122 canceledtensorcentralizercomputationseparate; nogivenlinktopolygontable. Routerank2linearity/dualitynotes.
- Scans123–125 realcyclotomicidentityT^(φ(n)/2)Psi_n(T+T^-1)=Phi_n(T), withnotationFswitch, givesmodpordinarymultiplicityφ(p^r),exceptionaltrace±2halfmultiplicityforp^r>2. Psi4=U preventscarelessuniversalhalfexponentwhenn4char2. TableT±1 atend125 mustT±2 inthisnormalization; Psi5mod5=(U−2)²andPsi10=(U+2)²check.
- Scan123 S0=1isdeliberatespecialinitialvalue; binomialcentralcoefficientmustnotbedoubled. NotcontradictiontoearlierSigma02, distinctdefinitions.
- Scan126 (zeta−1)^(p−1)=p*unit forprimep andnorm/residuecalc knowncyclotomictotallyramifiedprime; coefficientexpansionminuspsum shouldbechecked. Dedekind/normalityalln notprovedbylistingdistinctrootsawayfromp.
- Scans127–128 Psi_p(2)=Phi_p(1)=p foroddprime followsidentityevaluatedT1; sourceexplicitquestionansweredwithoutnewtheory. MoregenerallyPsi_p^r(2)=p. Norm2−alpha=p; norm(alpha−2) hasparitysign. QuotientB[T]/(T²−alpha T+1)→A question canbesettledforn>=3usingA=Z[zeta],B=Z[zeta+zeta^-1]: zeta²=alpha zeta−1spansA overB; linearindependenceoverFrac(B)sincezeta nonreal, sofreebasis1,zeta. Overgeneralbaseseparatespecialization/invariants.
- Scan129 coprimen,m cyclotomicinteger tensoriso followsrankandbezoutrootswithintegralbasissizeφ(nm)=φ(n)φ(m); normalityisnotautomatictensorofnormalringswithoutdisjointramificationhypotheses. InversionrequiresLaurentringbeforecyclotomicquotient; Z[T]notpreservedbyT↦T^-1.
- Scan130 ramifiedcoverfiberproduct normality/connectedness questionpredicateunresolved; thesepropertiesareindependentandneitherautomatic. Routearithmeticcovers/geometryseriesandretainuncertainword; don'tdecidewhichquestionfromdesiredapplication.
