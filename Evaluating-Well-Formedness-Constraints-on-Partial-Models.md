This page is dedicated to present the results of the paper **"Evaluating Well-Formedness Constraints on Partial Models"**.

**Under construction**

We illustrated our approach on a partial metamodel of Yakindu statechart modeling tool developed by Itemis. The partial metamodel we used is illustrated below:



We generated both a may- and a must-approximation from the graph pattern of
the designated constraint, and we evaluated those patterns on sample prototypical
instance models. The correctness of the generation was established by manually
inspecting the retrieved result set of the may and must patterns.

* Base indexing patterns

```java

// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.entryInRegion
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_entryInRegion(pm___,r,e)
{
	find mustType_Region(pm___,r);
	find mustType_Entry(pm___,e);
	// r is exported
	// e is exported
	find mustType_Region(pm___,r);
	find mustReference_vertices(pm___,r,virtual0);
	find mustEqual(pm___,virtual0,e);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_entryInRegion(pm___,r,e)
{
	find mayType_Region(pm___,r);
	find mayType_Entry(pm___,e);
	// r is exported
	// e is exported
	find mayType_Region(pm___,r);
	find mayReference_vertices(pm___,r,virtual0);
	find mayEqual(pm___,virtual0,e);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.noEntryInRegion
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_noEntryInRegion(pm___,r)
{
	find mustType_Region(pm___,r);
	// r is exported
	neg find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_entryInRegion(pm___,r,_0);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_noEntryInRegion(pm___,r)
{
	find mayType_Region(pm___,r);
	// r is exported
	neg find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_entryInRegion(pm___,r,_0);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.multipleEntryInRegion
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_multipleEntryInRegion(pm___,r)
{
	// r is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_entryInRegion(pm___,r,e1);
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_entryInRegion(pm___,r,e2);
	neg find mayEqual(pm___,e1,e2);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_multipleEntryInRegion(pm___,r)
{
	// r is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_entryInRegion(pm___,r,e1);
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_entryInRegion(pm___,r,e2);
	neg find mustEqual(pm___,e1,e2);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.transition
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,src,trg)
{
	// t is exported
	// src is exported
	// trg is exported
	find mustType_Transition(pm___,t);
	find mustReference_source(pm___,t,virtual0);
	find mustEqual(pm___,virtual0,src);
	find mustType_Transition(pm___,t);
	find mustReference_target(pm___,t,virtual1);
	find mustEqual(pm___,virtual1,trg);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,src,trg)
{
	// t is exported
	// src is exported
	// trg is exported
	find mayType_Transition(pm___,t);
	find mayReference_source(pm___,t,virtual0);
	find mayEqual(pm___,virtual0,src);
	find mayType_Transition(pm___,t);
	find mayReference_target(pm___,t,virtual1);
	find mayEqual(pm___,virtual1,trg);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.incomingToEntry
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_incomingToEntry(pm___,t,e)
{
	find mustType_Entry(pm___,e);
	// t is exported
	// e is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,_0,e);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_incomingToEntry(pm___,t,e)
{
	find mayType_Entry(pm___,e);
	// t is exported
	// e is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,_0,e);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.noOutgoingTransitionFromEntry
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_noOutgoingTransitionFromEntry(pm___,e)
{
	find mustType_Entry(pm___,e);
	// e is exported
	neg find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,e,_1);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_noOutgoingTransitionFromEntry(pm___,e)
{
	find mayType_Entry(pm___,e);
	// e is exported
	neg find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,e,_1);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.multipleTransitionFromEntry
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_multipleTransitionFromEntry(pm___,e,t1,t2)
{
	find mustType_Entry(pm___,e);
	// e is exported
	// t1 is exported
	// t2 is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t1,e,_0);
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t2,e,_1);
	neg find mayEqual(pm___,t1,t2);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_multipleTransitionFromEntry(pm___,e,t1,t2)
{
	find mayType_Entry(pm___,e);
	// e is exported
	// t1 is exported
	// t2 is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t1,e,_0);
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t2,e,_1);
	neg find mustEqual(pm___,t1,t2);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.outgoingTrainsitionToDifferentRegion
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_outgoingTrainsitionToDifferentRegion(pm___,e,trg)
{
	find mustType_Entry(pm___,e);
	// e is exported
	// trg is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,e,trg);
	find mustType_Region(pm___,r1);
	find mustReference_vertices(pm___,r1,virtual0);
	find mustEqual(pm___,virtual0,e);
	find mustType_Region(pm___,r2);
	find mustReference_vertices(pm___,r2,virtual1);
	find mustEqual(pm___,virtual1,trg);
	neg find mayEqual(pm___,r1,r2);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_outgoingTrainsitionToDifferentRegion(pm___,e,trg)
{
	find mayType_Entry(pm___,e);
	// e is exported
	// trg is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,e,trg);
	find mayType_Region(pm___,r1);
	find mayReference_vertices(pm___,r1,virtual0);
	find mayEqual(pm___,virtual0,e);
	find mayType_Region(pm___,r2);
	find mayReference_vertices(pm___,r2,virtual1);
	find mayEqual(pm___,virtual1,trg);
	neg find mustEqual(pm___,r1,r2);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.hasNoIncomingOrOutgoing
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasNoIncomingOrOutgoing(pm___,s)
{
	find mustType_Synchronization(pm___,s);
	// s is exported
	neg find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,_1,s);
}or{
	find mustType_Synchronization(pm___,s);
	// s is exported
	neg find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,s,_1);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasNoIncomingOrOutgoing(pm___,s)
{
	find mayType_Synchronization(pm___,s);
	// s is exported
	neg find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,_1,s);
}or{
	find mayType_Synchronization(pm___,s);
	// s is exported
	neg find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,s,_1);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.hasMultipleIncomingTrainsition
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasMultipleIncomingTrainsition(pm___,v)
{
	// v is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,src1,v);
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_1,src2,v);
	neg find mayEqual(pm___,src1,src2);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasMultipleIncomingTrainsition(pm___,v)
{
	// v is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,src1,v);
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_1,src2,v);
	neg find mustEqual(pm___,src1,src2);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.hasMultipleOutgoingTrainsition
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasMultipleOutgoingTrainsition(pm___,v)
{
	// v is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,v,trg1);
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_1,v,trg2);
	neg find mayEqual(pm___,trg1,trg2);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasMultipleOutgoingTrainsition(pm___,v)
{
	// v is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_0,v,trg1);
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,_1,v,trg2);
	neg find mustEqual(pm___,trg1,trg2);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.notSynchronizingStates
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_notSynchronizingStates(pm___,s)
{
	find mustType_Synchronization(pm___,s);
	// s is exported
	neg find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasMultipleOutgoingTrainsition(pm___,s);
	neg find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasMultipleIncomingTrainsition(pm___,s);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_notSynchronizingStates(pm___,s)
{
	find mayType_Synchronization(pm___,s);
	// s is exported
	neg find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasMultipleOutgoingTrainsition(pm___,s);
	neg find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_hasMultipleIncomingTrainsition(pm___,s);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.SynchronizedVerticesInSameRegion
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_SynchronizedVerticesInSameRegion(pm___,s,v1,v2)
{
	find mustType_Synchronization(pm___,s);
	// s is exported
	// v1 is exported
	// v2 is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,v1,s);
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,v2,s);
	find mustType_Region(pm___,r);
	find mustReference_vertices(pm___,r,virtual0);
	find mustEqual(pm___,virtual0,v1);
	find mustType_Region(pm___,r);
	find mustReference_vertices(pm___,r,virtual1);
	find mustEqual(pm___,virtual1,v2);
}or{
	find mustType_Synchronization(pm___,s);
	// s is exported
	// v1 is exported
	// v2 is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,s,v1);
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,s,v2);
	find mustType_Region(pm___,r);
	find mustReference_vertices(pm___,r,virtual0);
	find mustEqual(pm___,virtual0,v1);
	find mustType_Region(pm___,r);
	find mustReference_vertices(pm___,r,virtual1);
	find mustEqual(pm___,virtual1,v2);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_SynchronizedVerticesInSameRegion(pm___,s,v1,v2)
{
	find mayType_Synchronization(pm___,s);
	// s is exported
	// v1 is exported
	// v2 is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,v1,s);
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,v2,s);
	find mayType_Region(pm___,r);
	find mayReference_vertices(pm___,r,virtual0);
	find mayEqual(pm___,virtual0,v1);
	find mayType_Region(pm___,r);
	find mayReference_vertices(pm___,r,virtual1);
	find mayEqual(pm___,virtual1,v2);
}or{
	find mayType_Synchronization(pm___,s);
	// s is exported
	// v1 is exported
	// v2 is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,s,v1);
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,s,v2);
	find mayType_Region(pm___,r);
	find mayReference_vertices(pm___,r,virtual0);
	find mayEqual(pm___,virtual0,v1);
	find mayType_Region(pm___,r);
	find mayReference_vertices(pm___,r,virtual1);
	find mayEqual(pm___,virtual1,v2);
}
// Must and May queries for hu.bme.mit.inf.dslreasoner.partialsnapshot_mavo.yakindu.SynchronizedRegionsAreNotSiblings
pattern mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_SynchronizedRegionsAreNotSiblings(pm___,s,v1,v2)
{
	find mustType_Synchronization(pm___,s);
	// s is exported
	// v1 is exported
	// v2 is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,v1,s);
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,v2,s);
	find mustType_CompositeElement(pm___,r1);
	find mustReference_regions(pm___,r1,virtual0);
	find mustReference_vertices(pm___,virtual0,virtual1);
	find mustEqual(pm___,virtual1,v1);
	find mustType_CompositeElement(pm___,r2);
	find mustReference_regions(pm___,r2,virtual2);
	find mustReference_vertices(pm___,virtual2,virtual3);
	find mustEqual(pm___,virtual3,v2);
	neg find mayEqual(pm___,r1,r2);
}or{
	find mustType_Synchronization(pm___,s);
	// s is exported
	// v1 is exported
	// v2 is exported
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,s,v1);
	find mustPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,s,v2);
	find mustType_CompositeElement(pm___,r1);
	find mustReference_regions(pm___,r1,virtual0);
	find mustReference_vertices(pm___,virtual0,virtual1);
	find mustEqual(pm___,virtual1,v1);
	find mustType_CompositeElement(pm___,r2);
	find mustReference_regions(pm___,r2,virtual2);
	find mustReference_vertices(pm___,virtual2,virtual3);
	find mustEqual(pm___,virtual3,v2);
	neg find mayEqual(pm___,r1,r2);
}
pattern mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_SynchronizedRegionsAreNotSiblings(pm___,s,v1,v2)
{
	find mayType_Synchronization(pm___,s);
	// s is exported
	// v1 is exported
	// v2 is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,v1,s);
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,v2,s);
	find mayType_CompositeElement(pm___,r1);
	find mayReference_regions(pm___,r1,virtual0);
	find mayReference_vertices(pm___,virtual0,virtual1);
	find mayEqual(pm___,virtual1,v1);
	find mayType_CompositeElement(pm___,r2);
	find mayReference_regions(pm___,r2,virtual2);
	find mayReference_vertices(pm___,virtual2,virtual3);
	find mayEqual(pm___,virtual3,v2);
	neg find mustEqual(pm___,r1,r2);
}or{
	find mayType_Synchronization(pm___,s);
	// s is exported
	// v1 is exported
	// v2 is exported
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,s,v1);
	find mayPattern_hu_bme_mit_inf_dslreasoner_partialsnapshot_mavo_yakindu_transition(pm___,t,s,v2);
	find mayType_CompositeElement(pm___,r1);
	find mayReference_regions(pm___,r1,virtual0);
	find mayReference_vertices(pm___,virtual0,virtual1);
	find mayEqual(pm___,virtual1,v1);
	find mayType_CompositeElement(pm___,r2);
	find mayReference_regions(pm___,r2,virtual2);
	find mayReference_vertices(pm___,virtual2,virtual3);
	find mayEqual(pm___,virtual3,v2);
	neg find mustEqual(pm___,r1,r2);
}
```