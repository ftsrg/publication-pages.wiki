# Query-driven Synchronization

## Abstract

Views are key concepts of domain-specific modeling in order to provide specific focus of the designers by abstracting from unnecessary details of the underlying abstract model. Usually, these views are represented as models themselves (view models), computed from the source model. However, the efficient maintenance of views when the source model changes is challenging, as recalculation from scratch has to be avoided to achieve scalability. This benchmark aims to measure query-based view model creation performance from detailed source models with the EMF-IncQuery framework.

## Publication

**Paper:** Query-driven incremental synchronization of view models  
**Authors:** Csaba Debreceni, Ákos Horváth, Ábel Hegedüs, Zoltán Ujhelyi, István Ráth, Dániel Varró  
**Workshop:** 2nd Workshop on View-Based, Aspect-Oriented and Orthographic Software Modelling (VAO 2014)  
**Date:** July 22, 2014  
**Location:** York, United Kingdom (co-located with STAF 2014)  
**Pages:** 31:31–31:38  
**Publisher:** ACM  
**DOI:** [10.1145/2631675.2631677](https://doi.org/10.1145/2631675.2631677)

## Citation

```bibtex
@inproceedings{debreceni2014query,
  title={Query-driven incremental synchronization of view models},
  author={Debreceni, Csaba and Horv{\'a}th, {\'A}kos and Heged{\H{u}}s, {\'A}bel and Ujhelyi, Zolt{\'a}n and R{\'a}th, Istv{\'a}n and Varr{\'o}, D{\'a}niel},
  booktitle={Proceedings of the 2nd Workshop on View-Based, Aspect-Oriented and Orthographic Software Modelling},
  pages={31:31--31:38},
  year={2014},
  publisher={ACM},
  location={York, United Kingdom},
  doi={10.1145/2631675.2631677}
}
```

**Tags:** `view-models`, `model-synchronization`, `incremental-queries`, `EMF-IncQuery`, `view-based-modeling`, `railway-system`

## Case Study Overview

The benchmark uses a domain-specific model of a railway system that contains most typical class diagram constructs in the source metamodel. This metamodel will be instantiated and then abstracted to view model as an instance of view metamodel.

### Source metamodel

![Source Metamodel](https://github.com/FTSRG/publication-pages/wiki/query-driven-synchronization/Metamodel.png)

A train _route_ can be defined by a set of _sensors_ between two neighboring _signals_. The state of a _signal_ can be _stop_ (when it is red), _go_ (when it is green) or _failure_. Sensors are associated with _track elements_, which can be a track _segment_ or a _switch_. The status of a switch can be _left_, _right, straight_ or _failure_. A route can have associated _switch positions_, which describe the required state of a switch belonging to the route. Different route definitions can specify different states for a specific switch.

### View metamodel

![View Metamodel](https://github.com/FTSRG/publication-pages/wiki/query-driven-synchronization/ViewMetamodel.png)

View models consist of only connected _virtual switches_ which abstract the instances of source metamodel. A _VirtualSwitch_ represents a simple Switch from the source metamodel that is not in _Failure_ state. Two _VirtualSwitch_ elements are connected if the corresponding _Switch_ elements are connected in the source model. The _CountConnectedInFailure_ attribute shows the count of _Switch_es that are connected to this _VirtualSwitch_ and are in _Failure_ state.

### Derivation Rules

<table>

<tbody>

<tr>

<td>Name</td>

<td>_virtualSwitches_</td>

</tr>

<tr>

<td>Annotations</td>

<td>

<pre>@QueryBasedObject(eClass = "VirtualSwitch")</pre>

</td>

</tr>

<tr>

<td>Pattern</td>

<td>

<pre>
pattern virtualSwitches(switchElement : Switch)
{
	neg find switchesInFailure(switchElement);
}
</pre>

</td>

</tr>

<tr>

<td>Textual description</td>

<td>Finds the _Switch_ elements from the source models and creates _VirtualSwitch_ objects in the view model.</td>

</tr>

<tr>

<td>Name</td>

<td>_connectedTo_</td>

</tr>

<tr>

<td>Annotations</td>

<td>

<pre>
@TraceLookup(source = trg, target = t)
@TraceLookup(source = src, target = s)
@QueryBasedFeature(source = s, target = t, feature = "connectedTo")
</pre>
</td>

</tr>

<tr>

<td>Pattern</td>

<td>

<pre>
pattern connectedTo(src : Switch, trg : Switch)
{
	find connectedSwitches(s,t);
	neg find switchesInFailure(s);
	neg find switchesInFailure(t);
}
</pre>

</td>

</tr>

<tr>

<td>Textual description</td>

<td>Finds the connected _Switch_ pairs from the source models, where none of them are in _Failure_ state, then traces the corresponding _VirtualSwitch_ elements and sets _connectedTo_ reference.</td>

</tr>

<tr>

<td>Name</td>

</tr>

<tr>

<td>Annotations</td>

<td>

<pre>
@TraceLookup(source = src, target = s)
@QueryBasedFeature(source = s, target = c, feature = "CountConnectedInFailure")
</pre>

</td>

</tr>

<tr>

<td>Pattern</td>

<td>

<pre>
pattern countConnectedInFailure(src : Switch, c)
{
	c == count find connectedSwitchesInFailure(src, _);
}
</pre>

</td>

</tr>

<tr>

<td>Textual description</td>

<td>Counts the connected switches in failure state then traces the corresponding _VirtualSwitch_ and sets _CountConnectedInFailure_ attribute.</td>

</tr>

</tbody>

</table>

### Helper patterns

<table>

<tbody>

<tr>

<td>Name</td>

<td>_switchesInFailure_</td>

</tr>

<tr>

<td>Pattern</td>

<td>

<pre>
pattern switchesInFailure(switchElement : Switch)
{
	Switch.Switch_actualState(switchElement, ::PointStateKind_FAILURE);
}
</pre>

</td>

</tr>

<tr>

<td>Textual description</td>

<td>Finds the _Switch_ elements that are in _Failure_ state.</td>

</tr>

<tr>

<td>Name</td>

<td>_connectedSegments_</td>

</tr>

<tr>

<td>Pattern</td>

<td>

<pre>
pattern connectedSegments(source : Segment, target : Segment)
{
	Trackelement.TrackElement_connectsTo(source, target);
}
</pre>

</td>

</tr>

<tr>

<td>Textual description</td>

<td>Finds the connected _Segment_ pairs.</td>

</tr>

<tr>

<td>Name</td>

<td>_connectedSwitches_</td>

</tr>

<tr>

<td>Pattern</td>

<td>

<pre>
pattern connectedSwitches(source : Switch, target : Switch) {
	Trackelement.TrackElement_connectsTo(source, target);
} or {
	Trackelement.TrackElement_connectsTo(source, srcSegment);
	find connectedSegments+(srcSegment, trgSegment);
	Trackelement.TrackElement_connectsTo(trgSegment, target);
}
</pre>

</td>

</tr>

<tr>

<td>Textual description</td>

<td>Finds the connected _Switch_es. These _Switch_es can be connected directly or indirectly through some _Segment_ elements.</td>

</tr>

<tr>

<td>Name</td>

<td>_connectedSwitchesInFailure_</td>

</tr>

<tr>

<td>Pattern</td>

<td>

<pre>
pattern connectedSwitchesInFailure(source : Switch, target : Switch) {
	find connectedSwitches(source, target);
	neg find switchesInFailure(source);
	find switchesInFailure(target);
}
</pre>

</td>

</tr>

<tr>

<td>Textual description</td>

<td>Finds _Switch_ pairs that are connected where the target is in _Failure_ state but the source is not in _Failure_ state.</td>

</tr>

</tbody>

</table>

## Measurement

All measurements were executed on a developer PC with a 3.5 GHz Core i7 processor, 16 GB RAM, Windows 7 and Java 7. To avoid interference between different executions, each time a new JVM was created with a 2 GB heap limit. The time to start up and shut down the JVM was not included in the measurement results.

### Runtime Performance

#### Legend

* _Total time (ns):_ Model Load time + Transformation time + Pattern Load time + Rete Load time
* _Pattern Load time (ns):_ the required time to initialize the derivation rules
* _Transformation time (ns):_ the required time to execute the derivation rules and build up the view model
* _Model Load time (ns):_ the required time to load source model and metamodels
* _Rete Load time (ns):_ the required time to initialize the EMF-IncQuery enginge
* _Size:_ count of the objects in the source model

<table>

<tr>
<th>Example</th>
<th>Total time (ns)</th>
<th>Pattern Load time (ns)</th>
<th>Transformation time (ns)</th>
<th>Model Load time (ns)</th>
<th>Rete Load time (ns)</th>
<th>Size</th>
</tr>

<tr>
<td>Train 1</td>
<td>2671394975</td>
<td>509656729</td>
<td>355321177</td>
<td>1087638955</td>
<td>1228408588</td>
<td>6032</td>
</tr>

<tr>
<td> </td>
<td>2367238358</td>
<td>453831246</td>
<td>296549726</td>
<td>978870655</td>
<td>1091796681</td>
<td>6032</td>
</tr>

<tr>
<td> </td>
<td>2387372976</td>
<td>435701834</td>
<td>317077567</td>
<td>938900421</td>
<td>1131372817</td>
<td>6032</td>
</tr>

<tr>
<td> </td>
<td>2356045490</td>
<td>453368886</td>
<td>304705905</td>
<td>963283194</td>
<td>1088033054</td>
<td>6032</td>
</tr>

<tr>
<td> </td>
<td>2368727823</td>
<td>445738367</td>
<td>305975131</td>
<td>958117907</td>
<td>1104610866</td>
<td>6032</td>
</tr>

<tr>
<td> </td>
<td>2362009185</td>
<td>447577008</td>
<td>294226558</td>
<td>962009885</td>
<td>1105751156</td>
<td>6032</td>
</tr>

<tr>
<td> </td>
<td>2395180562</td>
<td>452372118</td>
<td>308036345</td>
<td>961733053</td>
<td>1125389286</td>
<td>6032</td>
</tr>

<tr>
<td> </td>
<td>2322076290</td>
<td>450173508</td>
<td>299207194</td>
<td>958891226</td>
<td>1063952200</td>
<td>6032</td>
</tr>

<tr>
<td> </td>
<td>2384421173</td>
<td>455479400</td>
<td>297189736</td>
<td>971408160</td>
<td>1115800816</td>
<td>6032</td>
</tr>

<tr>
<td> </td>
<td>2399245524</td>
<td>443077399</td>
<td>314282122</td>
<td>950041656</td>
<td>1134898117</td>
<td>6032</td>
</tr>

<tr>
<td>Train 2</td>
<td>3085963964</td>
<td>444044415</td>
<td>465501056</td>
<td>1155801388</td>
<td>1464633223</td>
<td>11710</td>
</tr>

<tr>
<td> </td>
<td>3127502715</td>
<td>439503383</td>
<td>569822256</td>
<td>1128403512</td>
<td>1429253319</td>
<td>11710</td>
</tr>

<tr>
<td> </td>
<td>3047750983</td>
<td>441944694</td>
<td>523073000</td>
<td>1138594068</td>
<td>1386058244</td>
<td>11710</td>
</tr>

<tr>
<td> </td>
<td>3222525113</td>
<td>436875962</td>
<td>467127042</td>
<td>1109680182</td>
<td>1645690469</td>
<td>11710</td>
</tr>

<tr>
<td> </td>
<td>3097677823</td>
<td>448164802</td>
<td>473030353</td>
<td>1131231338</td>
<td>1493391920</td>
<td>11710</td>
</tr>

<tr>
<td> </td>
<td>3036617333</td>
<td>443541509</td>
<td>526420943</td>
<td>1127680367</td>
<td>1382491520</td>
<td>11710</td>
</tr>

<tr>
<td> </td>
<td>3040201851</td>
<td>440058505</td>
<td>476345040</td>
<td>1132668003</td>
<td>1431161678</td>
<td>11710</td>
</tr>

<tr>
<td> </td>
<td>3154151191</td>
<td>461241816</td>
<td>563608275</td>
<td>1143739812</td>
<td>1446767225</td>
<td>11710</td>
</tr>

<tr>
<td> </td>
<td>3351079731</td>
<td>443876390</td>
<td>524427988</td>
<td>1157983662</td>
<td>1668643578</td>
<td>11710</td>
</tr>

<tr>
<td> </td>
<td>3125248390</td>
<td>444425970</td>
<td>554495000</td>
<td>1139229994</td>
<td>1431496560</td>
<td>11710</td>
</tr>

<tr>
<td>Train 4</td>
<td>4050028354</td>
<td>442377298</td>
<td>1085805274</td>
<td>1228868905</td>
<td>1735323838</td>
<td>23180</td>
</tr>

<tr>
<td> </td>
<td>4046885484</td>
<td>442084423</td>
<td>1009706027</td>
<td>1208577931</td>
<td>1828572354</td>
<td>23180</td>
</tr>

<tr>
<td> </td>
<td>4402571589</td>
<td>442311955</td>
<td>1105739780</td>
<td>1287112654</td>
<td>2009689984</td>
<td>23180</td>
</tr>

<tr>
<td> </td>
<td>4261890634</td>
<td>444326497</td>
<td>1055015992</td>
<td>1221566266</td>
<td>1985277456</td>
<td>23180</td>
</tr>

<tr>
<td> </td>
<td>4214780244</td>
<td>452378827</td>
<td>1012238060</td>
<td>1213052453</td>
<td>1989456476</td>
<td>23180</td>
</tr>

<tr>
<td> </td>
<td>4285286848</td>
<td>442803777</td>
<td>1060728525</td>
<td>1203556748</td>
<td>2020973280</td>
<td>23180</td>
</tr>

<tr>
<td> </td>
<td>4044949704</td>
<td>441373820</td>
<td>1058578631</td>
<td>1203219532</td>
<td>1783122370</td>
<td>23180</td>
</tr>

<tr>
<td> </td>
<td>4123525849</td>
<td>444612955</td>
<td>1077906675</td>
<td>1235372262</td>
<td>1810217452</td>
<td>23180</td>
</tr>

<tr>
<td> </td>
<td>4027886197</td>
<td>439615108</td>
<td>1028202117</td>
<td>1216622094</td>
<td>1783028439</td>
<td>23180</td>
</tr>

<tr>
<td> </td>
<td>4260971168</td>
<td>440365383</td>
<td>1060030758</td>
<td>1199576089</td>
<td>2001334276</td>
<td>23180</td>
</tr>

<tr>
<td>Train 8</td>
<td>6564483109</td>
<td>495478805</td>
<td>2678911436</td>
<td>1446046703</td>
<td>2439485006</td>
<td>46728</td>
</tr>

<tr>
<td> </td>
<td>6891715353</td>
<td>501968743</td>
<td>2755135534</td>
<td>1442999221</td>
<td>2693550552</td>
<td>46728</td>
</tr>

<tr>
<td> </td>
<td>6562924218</td>
<td>493986131</td>
<td>2694280115</td>
<td>1443131366</td>
<td>2425473939</td>
<td>46728</td>
</tr>

<tr>
<td> </td>
<td>6515051592</td>
<td>438112224</td>
<td>2622168820</td>
<td>1465205264</td>
<td>2427629959</td>
<td>46728</td>
</tr>

<tr>
<td> </td>
<td>6602688213</td>
<td>435748216</td>
<td>2724581368</td>
<td>1459845406</td>
<td>2418225559</td>
<td>46728</td>
</tr>

<tr>
<td> </td>
<td>6582888186</td>
<td>483571251</td>
<td>2698598864</td>
<td>1437905110</td>
<td>2446342788</td>
<td>46728</td>
</tr>

<tr>
<td> </td>
<td>6487792277</td>
<td>491303868</td>
<td>2632431428</td>
<td>1440782527</td>
<td>2414536317</td>
<td>46728</td>
</tr>

<tr>
<td> </td>
<td>6935608778</td>
<td>519232070</td>
<td>2891919549</td>
<td>1507922520</td>
<td>2535727329</td>
<td>46728</td>
</tr>

<tr>
<td> </td>
<td>7115764353</td>
<td>475664483</td>
<td>2887509786</td>
<td>1557997256</td>
<td>2670217346</td>
<td>46728</td>
</tr>

<tr>
<td> </td>
<td>6835130552</td>
<td>511607969</td>
<td>2710273635</td>
<td>1618764870</td>
<td>2506043623</td>
<td>46728</td>
</tr>

<tr>
<td>Train 16</td>
<td>13824759720</td>
<td>444229650</td>
<td>8126586167</td>
<td>1789580512</td>
<td>3908553077</td>
<td>87396</td>
</tr>

<tr>
<td> </td>
<td>13413586222</td>
<td>442039792</td>
<td>8005957570</td>
<td>1799130766</td>
<td>3608454422</td>
<td>87396</td>
</tr>

<tr>
<td> </td>
<td>13268855183</td>
<td>434819998</td>
<td>7933138880</td>
<td>1723300184</td>
<td>3612370029</td>
<td>87396</td>
</tr>

<tr>
<td> </td>
<td>13721455125</td>
<td>442863286</td>
<td>8221694035</td>
<td>1846210527</td>
<td>3653509724</td>
<td>87396</td>
</tr>

<tr>
<td> </td>
<td>13713059162</td>
<td>431877823</td>
<td>8367220855</td>
<td>1760778057</td>
<td>3585024078</td>
<td>87396</td>
</tr>

<tr>
<td> </td>
<td>13478051829</td>
<td>435233350</td>
<td>8050562473</td>
<td>1788058374</td>
<td>3639391601</td>
<td>87396</td>
</tr>

<tr>
<td> </td>
<td>13328868730</td>
<td>429726471</td>
<td>8006697926</td>
<td>1782177525</td>
<td>3539956815</td>
<td>87396</td>
</tr>

<tr>
<td> </td>
<td>13609567291</td>
<td>429297367</td>
<td>8089610032</td>
<td>1786087007</td>
<td>3733826788</td>
<td>87396</td>
</tr>

<tr>
<td> </td>
<td>13822880532</td>
<td>433364955</td>
<td>8405137168</td>
<td>1772379317</td>
<td>3645324375</td>
<td>87396</td>
</tr>

<tr>
<td> </td>
<td>13308229747</td>
<td>436706188</td>
<td>7934141484</td>
<td>1774284759</td>
<td>3599757999</td>
<td>87396</td>
</tr>

<tr>

<td>Train 32</td>
<td>41011124899</td>
<td>439375907</td>
<td>30247932368</td>
<td>2543499619</td>
<td>8219649156</td>
<td>175754</td>
</tr>

<tr>
<td> </td>
<td>44020724453</td>
<td>435012526</td>
<td>31933920368</td>
<td>2596659467</td>
<td>9490101444</td>
<td>175754</td>
</tr>

<tr>
<td> </td>
<td>41078047278</td>
<td>439858101</td>
<td>30324106875</td>
<td>2463835983</td>
<td>8290053371</td>
<td>175754</td>
</tr>

<tr>
<td> </td>
<td>40705214820</td>
<td>439824263</td>
<td>29861406515</td>
<td>2562324756</td>
<td>8281438626</td>
<td>175754</td>
</tr>

<tr>
<td> </td>
<td>41366412238</td>
<td>441804382</td>
<td>30478163553</td>
<td>2549251825</td>
<td>8338952228</td>
<td>175754</td>
</tr>

<tr>
<td> </td>
<td>40952707875</td>
<td>436851459</td>
<td>30130131012</td>
<td>2586974443</td>
<td>8235558371</td>
<td>175754</td>
</tr>

<tr>
<td> </td>
<td>41466539540</td>
<td>439972742</td>
<td>30499219387</td>
<td>2544440964</td>
<td>8422835141</td>
<td>175754</td>
</tr>

<tr>
<td> </td>
<td>41480441215</td>
<td>448951248</td>
<td>30363510903</td>
<td>2470273413</td>
<td>8646609936</td>
<td>175754</td>
</tr>

<tr>
<td> </td>
<td>42084538383</td>
<td>477098524</td>
<td>31026026553</td>
<td>2571142239</td>
<td>8487324377</td>
<td>175754</td>
</tr>

<tr>
<td> </td>
<td>40676082152</td>
<td>442398010</td>
<td>29820580115</td>
<td>2511417483</td>
<td>8344039922</td>
<td>175754</td>
</tr>

</table>

### Memory usage

#### Legend

* _Source model (KB):_ memory size of the source model
* _View model + RETE Network (KB):_ memory size of the view model and the EMF-IncQuery engine

<table>


<tr>
<th>Example</th>
<th>Source model (KB)</th>
<th>View model + RETE Network (KB)</th>
</tr>

<tr>
<td>Train 1</td>
<td>47917</td>
<td>164175</td>
</tr>

<tr>
<td> </td>
<td>47715</td>
<td>167346</td>
</tr>

<tr>
<td> </td>
<td>50244</td>
<td>162089</td>
</tr>

<tr>
<td> </td>
<td>47196</td>
<td>162530</td>
</tr>

<tr>
<td> </td>
<td>51661</td>
<td>159461</td>
</tr>

<tr>
<td> </td>
<td>47199</td>
<td>162551</td>
</tr>

<tr>
<td> </td>
<td>47709</td>
<td>162091</td>
</tr>

<tr>
<td> </td>
<td>47713</td>
<td>162094</td>
</tr>

<tr>
<td> </td>
<td>47191</td>
<td>164388</td>
</tr>

<tr>
<td> </td>
<td>48270</td>
<td>159852</td>
</tr>

<tr>
<td>Train 2</td>
<td>58918</td>
<td>106326</td>
</tr>

<tr>
<td> </td>
<td>59661</td>
<td>109397</td>
</tr>

<tr>
<td> </td>
<td>58187</td>
<td>110473</td>
</tr>

<tr>
<td> </td>
<td>58179</td>
<td>105849</td>
</tr>

<tr>
<td> </td>
<td>58918</td>
<td>105786</td>
</tr>

<tr>
<td> </td>
<td>58060</td>
<td>106108</td>
</tr>

<tr>
<td> </td>
<td>58907</td>
<td>109748</td>
</tr>

<tr>
<td> </td>
<td>58174</td>
<td>107122</td>
</tr>

<tr>
<td> </td>
<td>58057</td>
<td>109697</td>
</tr>

<tr>
<td> </td>
<td>58913</td>
<td>106300</td>
</tr>

<tr>
<td>Train 3</td>
<td>80833</td>
<td>251903</td>
</tr>

<tr>
<td> </td>
<td>82160</td>
<td>242792</td>
</tr>

<tr>
<td> </td>
<td>82153</td>
<td>270047</td>
</tr>

<tr>
<td> </td>
<td>80993</td>
<td>250525</td>
</tr>

<tr>
<td> </td>
<td>81041</td>
<td>255030</td>
</tr>

<tr>
<td> </td>
<td>81862</td>
<td>242751</td>
</tr>

<tr>
<td> </td>
<td>81027</td>
<td>252238</td>
</tr>

<tr>
<td> </td>
<td>81844</td>
<td>250429</td>
</tr>

<tr>
<td> </td>
<td>82119</td>
<td>260514</td>
</tr>

<tr>
<td> </td>
<td>82154</td>
<td>251669</td>
</tr>

<tr>
<td>Train 4</td>
<td>131667</td>
<td>216696</td>
</tr>

<tr>
<td> </td>
<td>133095</td>
<td>216401</td>

</tr>

<tr>
<td> </td>
<td>131654</td>
<td>194725</td>
</tr>

<tr>
<td> </td>
<td>133098</td>
<td>205545</td>
</tr>

<tr>
<td> </td>
<td>131646</td>
<td>229694</td>
</tr>

<tr>
<td> </td>
<td>134866</td>
<td>204242</td>
</tr>

<tr>
<td> </td>
<td>133108</td>
<td>204911</td>
</tr>

<tr>
<td> </td>
<td>133112</td>
<td>205230</td>
</tr>

<tr>
<td> </td>
<td>131672</td>
<td>217605</td>
</tr>

<tr>
<td> </td>
<td>132644</td>
<td>217385</td>
</tr>

<tr>
<td>Train 5</td>
<td>219128</td>
<td>365446</td>
</tr>

<tr>
<td> </td>
<td>219156</td>
<td>399949</td>
</tr>

<tr>
<td> </td>
<td>219119</td>
<td>386020</td>
</tr>

<tr>
<td> </td>
<td>221104</td>
<td>341331</td>
</tr>

<tr>
<td> </td>
<td>219135</td>
<td>328297</td>
</tr>

<tr>
<td> </td>
<td>220393</td>
<td>357009</td>
</tr>

<tr>
<td> </td>
<td>221113</td>
<td>335394</td>
</tr>

<tr>
<td> </td>
<td>219124</td>
<td>351458</td>
</tr>

<tr>
<td> </td>
<td>221134</td>
<td>377458</td>
</tr>

<tr>
<td> </td>
<td>220539</td>
<td>377287</td>
</tr>

<tr>
<td>Train 6</td>
<td>266829</td>
<td>860475</td>
</tr>

<tr>
<td> </td>
<td>266880</td>
<td>908782</td>
</tr>

<tr>
<td> </td>
<td>266865</td>
<td>902767</td>
</tr>

<tr>
<td> </td>
<td>253949</td>
<td>683224</td>
</tr>

<tr>
<td> </td>
<td>261000</td>
<td>634433</td>
</tr>

<tr>
<td> </td>
<td>267694</td>
<td>790160</td>
</tr>

<tr>
<td> </td>
<td>266848</td>
<td>660281</td>
</tr>

<tr>
<td></td>
<td>268886</td>
<td>905946</td>
</tr>

<tr>
<td> </td>
<td>268838</td>
<td>681521</td>
</tr>

<tr>
<td> </td>
<td>256394</td>
<td>948193</td>
</tr>

</table>
