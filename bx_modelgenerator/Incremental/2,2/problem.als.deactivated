one sig util'language {
	what_FixReport_ChangingMeasure: FixReport->ChangingMeasure,
	what_FixReport_NewMeasure: FixReport->NewMeasure,
	what_ChangingReport_FixMeasure: ChangingReport->FixMeasure,
	what_ChangingReport_ChangingMeasure: ChangingReport->ChangingMeasure,
	what_ChangingReport_NewMeasure: ChangingReport->NewMeasure,
	what_NewReport_FixMeasure: NewReport->FixMeasure,
	what_NewReport_ChangingMeasure: NewReport->ChangingMeasure,
	what_NewReport_NewMeasure: NewReport->NewMeasure,
	where_FixReport_ChangingHost: FixReport->ChangingHost,
	where_FixReport_NewHost: FixReport->NewHost,
	where_ChangingReport_FixHost: ChangingReport->FixHost,
	where_ChangingReport_ChangingHost: ChangingReport->ChangingHost,
	where_ChangingReport_NewHost: ChangingReport->NewHost,
	where_NewReport_FixHost: NewReport->FixHost,
	where_NewReport_ChangingHost: NewReport->ChangingHost,
	where_NewReport_NewHost: NewReport->NewHost,
	triggers_FixSensor_NewTrigger: FixSensor->NewTrigger,
	triggers_NewSensor_NewTrigger: NewSensor->NewTrigger,
	triggers_NewSensor_FixPeriodicTrigger: NewSensor->FixPeriodicTrigger,
	triggers_NewSensor_FixEventFinishedTrigger: NewSensor->FixEventFinishedTrigger,
	type_FixMeasure_ChangingMeasurementType: FixMeasure->ChangingMeasurementType,
	type_FixMeasure_NewMeasurementType: FixMeasure->NewMeasurementType,
	type_ChangingMeasure_FixMeasurementType: ChangingMeasure->FixMeasurementType,
	type_ChangingMeasure_ChangingMeasurementType: ChangingMeasure->ChangingMeasurementType,
	type_ChangingMeasure_NewMeasurementType: ChangingMeasure->NewMeasurementType,
	type_NewMeasure_FixMeasurementType: NewMeasure->FixMeasurementType,
	type_NewMeasure_ChangingMeasurementType: NewMeasure->ChangingMeasurementType,
	type_NewMeasure_NewMeasurementType: NewMeasure->NewMeasurementType,
	actions_FixSensor_NewAction: FixSensor->NewAction,
	actions_FixSensor_ChangingMeasure: FixSensor->ChangingMeasure,
	actions_FixSensor_ChangingReport: FixSensor->ChangingReport,
	actions_NewSensor_NewAction: NewSensor->NewAction,
	actions_NewSensor_ChangingMeasure: NewSensor->ChangingMeasure,
	actions_NewSensor_FixMeasure: NewSensor->FixMeasure,
	actions_NewSensor_ChangingReport: NewSensor->ChangingReport,
	actions_NewSensor_FixReport: NewSensor->FixReport,
	when_NewAction_NewTrigger: NewAction->NewTrigger,
	when_NewAction_FixPeriodicTrigger: NewAction->FixPeriodicTrigger,
	when_NewAction_FixEventFinishedTrigger: NewAction->FixEventFinishedTrigger,
	when_ChangingMeasure_NewTrigger: ChangingMeasure->NewTrigger,
	when_ChangingMeasure_FixPeriodicTrigger: ChangingMeasure->FixPeriodicTrigger,
	when_ChangingMeasure_FixEventFinishedTrigger: ChangingMeasure->FixEventFinishedTrigger,
	when_FixMeasure_NewTrigger: FixMeasure->NewTrigger,
	when_ChangingReport_NewTrigger: ChangingReport->NewTrigger,
	when_ChangingReport_FixPeriodicTrigger: ChangingReport->FixPeriodicTrigger,
	when_ChangingReport_FixEventFinishedTrigger: ChangingReport->FixEventFinishedTrigger,
	when_FixReport_NewTrigger: FixReport->NewTrigger,
	triggeredBy_FixEventFinishedTrigger_NewAction: FixEventFinishedTrigger->NewAction,
	triggeredBy_FixEventFinishedTrigger_ChangingMeasure: FixEventFinishedTrigger->ChangingMeasure,
	triggeredBy_FixEventFinishedTrigger_ChangingReport: FixEventFinishedTrigger->ChangingReport,
	triggeredBy_NewEventFinishedTrigger_NewAction: NewEventFinishedTrigger->NewAction,
	triggeredBy_NewEventFinishedTrigger_ChangingMeasure: NewEventFinishedTrigger->ChangingMeasure,
	triggeredBy_NewEventFinishedTrigger_FixMeasure: NewEventFinishedTrigger->FixMeasure,
	triggeredBy_NewEventFinishedTrigger_ChangingReport: NewEventFinishedTrigger->ChangingReport,
	triggeredBy_NewEventFinishedTrigger_FixReport: NewEventFinishedTrigger->FixReport,
	match'object'1: one NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport)))
}
abstract sig util'object {
}
enum FixSensor {
	o10sensor2
}
sig NewSensor extends util'object {
}
abstract sig NewTrigger extends util'object {
}
abstract sig NewAction extends util'object {
}
enum FixPeriodicTrigger {
	o11periodicTrigger_2
}
sig NewPeriodicTrigger extends NewTrigger {
}
enum FixEventFinishedTrigger {
	o12measurementsFinished_0_1_2, o13measurementsFinished_0_2_2, o14measurementsFinished_1_1_2, o15measurementsFinished_1_2_2
}
sig NewEventFinishedTrigger extends NewTrigger {
}
enum FixMeasure {
	o17measureB_0_1_2, o19measureB_0_2_2, o20measureA_1_1_2, o21measureB_1_1_2
}
enum ChangingMeasure {
	o16measureA_0_1_2, o18measureA_0_2_2, o22measureA_1_2_2, o23measureB_1_2_2
}
sig NewMeasure extends NewAction {
}
enum FixReport {
	o26report_1_1_2
}
enum ChangingReport {
	o24report_0_1_2, o25report_0_2_2, o27report_1_2_2
}
sig NewReport extends NewAction {
}
enum FixMeasurementType {
	o7typeB_0_2
}
enum ChangingMeasurementType {
	o8typeA_1_2, o9typeB_1_2
}
sig NewMeasurementType extends util'object {
}
enum FixHost {
	o4hostA_1_2
}
enum ChangingHost {
	o2hostA_0_2, o3hostB_0_2
}
sig NewHost extends util'object {
}
enum util'boolean {
	util'boolean'true, util'boolean'false
}
pred what_FixReport_FixMeasure [ from: FixReport , to: FixMeasure ] { from = o26report_1_1_2 && to = o20measureA_1_1_2 || from = o26report_1_1_2 && to = o21measureB_1_1_2 } pred where_FixReport_FixHost [ from: FixReport , to: FixHost ] { from = o26report_1_1_2 && to = o4hostA_1_2 } pred triggers_FixSensor_FixPeriodicTrigger [ from: FixSensor , to: FixPeriodicTrigger ] { from = o10sensor2 && to = o11periodicTrigger_2 } pred triggers_FixSensor_FixEventFinishedTrigger [ from: FixSensor , to: FixEventFinishedTrigger ] { from = o10sensor2 && to = o12measurementsFinished_0_1_2 || (from = o10sensor2 && to = o13measurementsFinished_0_2_2 || (from = o10sensor2 && to = o14measurementsFinished_1_1_2 || from = o10sensor2 && to = o15measurementsFinished_1_2_2)) } pred type_FixMeasure_FixMeasurementType [ from: FixMeasure , to: FixMeasurementType ] { from = o17measureB_0_1_2 && to = o7typeB_0_2 || from = o19measureB_0_2_2 && to = o7typeB_0_2 } pred actions_FixSensor_FixMeasure [ from: FixSensor , to: FixMeasure ] { from = o10sensor2 && to = o17measureB_0_1_2 || (from = o10sensor2 && to = o19measureB_0_2_2 || (from = o10sensor2 && to = o20measureA_1_1_2 || from = o10sensor2 && to = o21measureB_1_1_2)) } pred actions_FixSensor_FixReport [ from: FixSensor , to: FixReport ] { from = o10sensor2 && to = o26report_1_1_2 } pred when_FixMeasure_FixPeriodicTrigger [ from: FixMeasure , to: FixPeriodicTrigger ] { from = o17measureB_0_1_2 && to = o11periodicTrigger_2 || (from = o19measureB_0_2_2 && to = o11periodicTrigger_2 || (from = o20measureA_1_1_2 && to = o11periodicTrigger_2 || from = o21measureB_1_1_2 && to = o11periodicTrigger_2)) } pred when_FixMeasure_FixEventFinishedTrigger [ from: FixMeasure , to: FixEventFinishedTrigger ] { util'boolean'false = util'boolean'true } pred when_FixReport_FixPeriodicTrigger [ from: FixReport , to: FixPeriodicTrigger ] { util'boolean'false = util'boolean'true } pred when_FixReport_FixEventFinishedTrigger [ from: FixReport , to: FixEventFinishedTrigger ] { from = o26report_1_1_2 && to = o14measurementsFinished_1_1_2 } pred triggeredBy_FixEventFinishedTrigger_FixMeasure [ from: FixEventFinishedTrigger , to: FixMeasure ] { from = o12measurementsFinished_0_1_2 && to = o17measureB_0_1_2 || (from = o13measurementsFinished_0_2_2 && to = o19measureB_0_2_2 || (from = o14measurementsFinished_1_1_2 && to = o20measureA_1_1_2 || from = o14measurementsFinished_1_1_2 && to = o21measureB_1_1_2)) } pred triggeredBy_FixEventFinishedTrigger_FixReport [ from: FixEventFinishedTrigger , to: FixReport ] { util'boolean'false = util'boolean'true } pred pattern'dataflow [ param_type: NewMeasurementType + (ChangingMeasurementType + FixMeasurementType) , param_host: NewHost + (ChangingHost + FixHost) ] { some param_m: NewMeasure + (ChangingMeasure + FixMeasure), param_r: NewReport + (ChangingReport + FixReport) {
		(type_FixMeasure_FixMeasurementType [ param_m , param_type ] || (param_m->param_type in util'language.type_FixMeasure_ChangingMeasurementType || (param_m->param_type in util'language.type_FixMeasure_NewMeasurementType || (param_m->param_type in util'language.type_ChangingMeasure_FixMeasurementType || (param_m->param_type in util'language.type_ChangingMeasure_ChangingMeasurementType || (param_m->param_type in util'language.type_ChangingMeasure_NewMeasurementType || (param_m->param_type in util'language.type_NewMeasure_FixMeasurementType || (param_m->param_type in util'language.type_NewMeasure_ChangingMeasurementType || param_m->param_type in util'language.type_NewMeasure_NewMeasurementType)))))))) && (what_FixReport_FixMeasure [ param_r , param_m ] || (param_r->param_m in util'language.what_FixReport_ChangingMeasure || (param_r->param_m in util'language.what_FixReport_NewMeasure || (param_r->param_m in util'language.what_ChangingReport_FixMeasure || (param_r->param_m in util'language.what_ChangingReport_ChangingMeasure || (param_r->param_m in util'language.what_ChangingReport_NewMeasure || (param_r->param_m in util'language.what_NewReport_FixMeasure || (param_r->param_m in util'language.what_NewReport_ChangingMeasure || param_r->param_m in util'language.what_NewReport_NewMeasure)))))))) && (where_FixReport_FixHost [ param_r , param_host ] || (param_r->param_host in util'language.where_FixReport_ChangingHost || (param_r->param_host in util'language.where_FixReport_NewHost || (param_r->param_host in util'language.where_ChangingReport_FixHost || (param_r->param_host in util'language.where_ChangingReport_ChangingHost || (param_r->param_host in util'language.where_ChangingReport_NewHost || (param_r->param_host in util'language.where_NewReport_FixHost || (param_r->param_host in util'language.where_NewReport_ChangingHost || param_r->param_host in util'language.where_NewReport_NewHost))))))))
}
} pred pattern'afterS [ a: NewTrigger + (FixPeriodicTrigger + FixEventFinishedTrigger) , b: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))) ] { (b->a in util'language.when_NewAction_NewTrigger || (util'boolean'true = util'boolean'false || (b->a in util'language.when_NewAction_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || (b->a in util'language.when_NewAction_FixEventFinishedTrigger || (b->a in util'language.when_ChangingMeasure_NewTrigger || (util'boolean'true = util'boolean'false || (b->a in util'language.when_ChangingMeasure_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || (b->a in util'language.when_ChangingMeasure_FixEventFinishedTrigger || (b->a in util'language.when_FixMeasure_NewTrigger || (util'boolean'true = util'boolean'false || (when_FixMeasure_FixPeriodicTrigger [ b , a ] || (util'boolean'true = util'boolean'false || (when_FixMeasure_FixEventFinishedTrigger [ b , a ] || (b->a in util'language.when_ChangingReport_NewTrigger || (util'boolean'true = util'boolean'false || (b->a in util'language.when_ChangingReport_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || (b->a in util'language.when_ChangingReport_FixEventFinishedTrigger || (b->a in util'language.when_FixReport_NewTrigger || (util'boolean'true = util'boolean'false || (when_FixReport_FixPeriodicTrigger [ b , a ] || (util'boolean'true = util'boolean'false || when_FixReport_FixEventFinishedTrigger [ b , a ])))))))))))))))))))))))) && some periodicT: NewPeriodicTrigger + FixPeriodicTrigger {
		a = periodicT
}
} pred pattern'afterM [ param_a: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))) , param_b: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))) ] { some innerTrigger: NewTrigger + (FixPeriodicTrigger + FixEventFinishedTrigger) {
		(param_b->innerTrigger in util'language.when_NewAction_NewTrigger || (util'boolean'true = util'boolean'false || (param_b->innerTrigger in util'language.when_NewAction_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || (param_b->innerTrigger in util'language.when_NewAction_FixEventFinishedTrigger || (param_b->innerTrigger in util'language.when_ChangingMeasure_NewTrigger || (util'boolean'true = util'boolean'false || (param_b->innerTrigger in util'language.when_ChangingMeasure_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || (param_b->innerTrigger in util'language.when_ChangingMeasure_FixEventFinishedTrigger || (param_b->innerTrigger in util'language.when_FixMeasure_NewTrigger || (util'boolean'true = util'boolean'false || (when_FixMeasure_FixPeriodicTrigger [ param_b , innerTrigger ] || (util'boolean'true = util'boolean'false || (when_FixMeasure_FixEventFinishedTrigger [ param_b , innerTrigger ] || (param_b->innerTrigger in util'language.when_ChangingReport_NewTrigger || (util'boolean'true = util'boolean'false || (param_b->innerTrigger in util'language.when_ChangingReport_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || (param_b->innerTrigger in util'language.when_ChangingReport_FixEventFinishedTrigger || (param_b->innerTrigger in util'language.when_FixReport_NewTrigger || (util'boolean'true = util'boolean'false || (when_FixReport_FixPeriodicTrigger [ param_b , innerTrigger ] || (util'boolean'true = util'boolean'false || when_FixReport_FixEventFinishedTrigger [ param_b , innerTrigger ])))))))))))))))))))))))) && (innerTrigger->param_a in util'language.triggeredBy_FixEventFinishedTrigger_NewAction || (innerTrigger->param_a in util'language.triggeredBy_FixEventFinishedTrigger_ChangingMeasure || (triggeredBy_FixEventFinishedTrigger_FixMeasure [ innerTrigger , param_a ] || (innerTrigger->param_a in util'language.triggeredBy_FixEventFinishedTrigger_ChangingReport || (triggeredBy_FixEventFinishedTrigger_FixReport [ innerTrigger , param_a ] || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (innerTrigger->param_a in util'language.triggeredBy_NewEventFinishedTrigger_NewAction || (innerTrigger->param_a in util'language.triggeredBy_NewEventFinishedTrigger_ChangingMeasure || (innerTrigger->param_a in util'language.triggeredBy_NewEventFinishedTrigger_FixMeasure || (innerTrigger->param_a in util'language.triggeredBy_NewEventFinishedTrigger_ChangingReport || innerTrigger->param_a in util'language.triggeredBy_NewEventFinishedTrigger_FixReport))))))))))))))
}
} pred patter'afterL [ a: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))) , b: NewPeriodicTrigger + FixPeriodicTrigger ] { ! (some innerTrigger: NewEventFinishedTrigger + FixEventFinishedTrigger {
		innerTrigger->a in util'language.triggeredBy_FixEventFinishedTrigger_NewAction || (innerTrigger->a in util'language.triggeredBy_FixEventFinishedTrigger_ChangingMeasure || (triggeredBy_FixEventFinishedTrigger_FixMeasure [ innerTrigger , a ] || (innerTrigger->a in util'language.triggeredBy_FixEventFinishedTrigger_ChangingReport || (triggeredBy_FixEventFinishedTrigger_FixReport [ innerTrigger , a ] || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (innerTrigger->a in util'language.triggeredBy_NewEventFinishedTrigger_NewAction || (innerTrigger->a in util'language.triggeredBy_NewEventFinishedTrigger_ChangingMeasure || (innerTrigger->a in util'language.triggeredBy_NewEventFinishedTrigger_FixMeasure || (innerTrigger->a in util'language.triggeredBy_NewEventFinishedTrigger_ChangingReport || innerTrigger->a in util'language.triggeredBy_NewEventFinishedTrigger_FixReport)))))))))))))
}) } fact assertion'1 {
	all s: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))) {
			some t: NewTrigger + (FixPeriodicTrigger + FixEventFinishedTrigger) {
					s->t in util'language.when_NewAction_NewTrigger || (util'boolean'true = util'boolean'false || (s->t in util'language.when_NewAction_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || (s->t in util'language.when_NewAction_FixEventFinishedTrigger || (s->t in util'language.when_ChangingMeasure_NewTrigger || (util'boolean'true = util'boolean'false || (s->t in util'language.when_ChangingMeasure_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || (s->t in util'language.when_ChangingMeasure_FixEventFinishedTrigger || (s->t in util'language.when_FixMeasure_NewTrigger || (util'boolean'true = util'boolean'false || (when_FixMeasure_FixPeriodicTrigger [ s , t ] || (util'boolean'true = util'boolean'false || (when_FixMeasure_FixEventFinishedTrigger [ s , t ] || (s->t in util'language.when_ChangingReport_NewTrigger || (util'boolean'true = util'boolean'false || (s->t in util'language.when_ChangingReport_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || (s->t in util'language.when_ChangingReport_FixEventFinishedTrigger || (s->t in util'language.when_FixReport_NewTrigger || (util'boolean'true = util'boolean'false || (when_FixReport_FixPeriodicTrigger [ s , t ] || (util'boolean'true = util'boolean'false || when_FixReport_FixEventFinishedTrigger [ s , t ])))))))))))))))))))))))
			}
	}
}
fact assertion'2 {
	all s: NewEventFinishedTrigger + FixEventFinishedTrigger {
			some t: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))) {
					s->t in util'language.triggeredBy_FixEventFinishedTrigger_NewAction || (s->t in util'language.triggeredBy_FixEventFinishedTrigger_ChangingMeasure || (triggeredBy_FixEventFinishedTrigger_FixMeasure [ s , t ] || (s->t in util'language.triggeredBy_FixEventFinishedTrigger_ChangingReport || (triggeredBy_FixEventFinishedTrigger_FixReport [ s , t ] || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (s->t in util'language.triggeredBy_NewEventFinishedTrigger_NewAction || (s->t in util'language.triggeredBy_NewEventFinishedTrigger_ChangingMeasure || (s->t in util'language.triggeredBy_NewEventFinishedTrigger_FixMeasure || (s->t in util'language.triggeredBy_NewEventFinishedTrigger_ChangingReport || s->t in util'language.triggeredBy_NewEventFinishedTrigger_FixReport)))))))))))))
			}
	}
}
fact assertion'3 {
	all s: NewReport + (ChangingReport + FixReport) {
			some t: NewMeasure + (ChangingMeasure + FixMeasure) {
					what_FixReport_FixMeasure [ s , t ] || (s->t in util'language.what_FixReport_ChangingMeasure || (s->t in util'language.what_FixReport_NewMeasure || (s->t in util'language.what_ChangingReport_FixMeasure || (s->t in util'language.what_ChangingReport_ChangingMeasure || (s->t in util'language.what_ChangingReport_NewMeasure || (s->t in util'language.what_NewReport_FixMeasure || (s->t in util'language.what_NewReport_ChangingMeasure || s->t in util'language.what_NewReport_NewMeasure)))))))
			}
	}
}
fact assertion'4 {
	all s: NewMeasure + (ChangingMeasure + FixMeasure) {
			some t: NewMeasurementType + (ChangingMeasurementType + FixMeasurementType) {
					type_FixMeasure_FixMeasurementType [ s , t ] || (s->t in util'language.type_FixMeasure_ChangingMeasurementType || (s->t in util'language.type_FixMeasure_NewMeasurementType || (s->t in util'language.type_ChangingMeasure_FixMeasurementType || (s->t in util'language.type_ChangingMeasure_ChangingMeasurementType || (s->t in util'language.type_ChangingMeasure_NewMeasurementType || (s->t in util'language.type_NewMeasure_FixMeasurementType || (s->t in util'language.type_NewMeasure_ChangingMeasurementType || s->t in util'language.type_NewMeasure_NewMeasurementType)))))))
			}
	}
}
fact assertion'5 {
	all s: NewReport + (ChangingReport + FixReport) {
			some t: NewHost + (ChangingHost + FixHost) {
					where_FixReport_FixHost [ s , t ] || (s->t in util'language.where_FixReport_ChangingHost || (s->t in util'language.where_FixReport_NewHost || (s->t in util'language.where_ChangingReport_FixHost || (s->t in util'language.where_ChangingReport_ChangingHost || (s->t in util'language.where_ChangingReport_NewHost || (s->t in util'language.where_NewReport_FixHost || (s->t in util'language.where_NewReport_ChangingHost || s->t in util'language.where_NewReport_NewHost)))))))
			}
	}
}
fact assertion'6 {
	all m: NewMeasure + (ChangingMeasure + FixMeasure) {
			some r: NewReport + (ChangingReport + FixReport) {
					what_FixReport_FixMeasure [ r , m ] || (r->m in util'language.what_FixReport_ChangingMeasure || (r->m in util'language.what_FixReport_NewMeasure || (r->m in util'language.what_ChangingReport_FixMeasure || (r->m in util'language.what_ChangingReport_ChangingMeasure || (r->m in util'language.what_ChangingReport_NewMeasure || (r->m in util'language.what_NewReport_FixMeasure || (r->m in util'language.what_NewReport_ChangingMeasure || r->m in util'language.what_NewReport_NewMeasure)))))))
			}
	}
}
fact assertion'7 {
	all sub: NewTrigger + (FixPeriodicTrigger + FixEventFinishedTrigger) {
			some super: NewSensor + FixSensor {
					super->sub in util'language.triggers_FixSensor_NewTrigger || (util'boolean'true = util'boolean'false || (triggers_FixSensor_FixPeriodicTrigger [ super , sub ] || (util'boolean'true = util'boolean'false || (triggers_FixSensor_FixEventFinishedTrigger [ super , sub ] || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (super->sub in util'language.triggers_NewSensor_NewTrigger || (util'boolean'true = util'boolean'false || (super->sub in util'language.triggers_NewSensor_FixPeriodicTrigger || (util'boolean'true = util'boolean'false || super->sub in util'language.triggers_NewSensor_FixEventFinishedTrigger)))))))))))))
			}
	}
}
fact assertion'8 {
	all sub: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))) {
			some super: NewSensor + FixSensor {
					super->sub in util'language.actions_FixSensor_NewAction || (super->sub in util'language.actions_FixSensor_ChangingMeasure || (actions_FixSensor_FixMeasure [ super , sub ] || (super->sub in util'language.actions_FixSensor_ChangingReport || (actions_FixSensor_FixReport [ super , sub ] || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (util'boolean'true = util'boolean'false || (super->sub in util'language.actions_NewSensor_NewAction || (super->sub in util'language.actions_NewSensor_ChangingMeasure || (super->sub in util'language.actions_NewSensor_FixMeasure || (super->sub in util'language.actions_NewSensor_ChangingReport || super->sub in util'language.actions_NewSensor_FixReport)))))))))))))
			}
	}
}
fact assertion'9 {
	(o11periodicTrigger_2 != o11periodicTrigger_2 || o19measureB_0_2_2 != util'language.match'object'1) && ((o11periodicTrigger_2 != o11periodicTrigger_2 || o21measureB_1_1_2 != util'language.match'object'1) && ((o11periodicTrigger_2 != o11periodicTrigger_2 || o16measureA_0_1_2 != util'language.match'object'1) && ((o11periodicTrigger_2 != o11periodicTrigger_2 || o18measureA_0_2_2 != util'language.match'object'1) && ((o11periodicTrigger_2 != o11periodicTrigger_2 || o23measureB_1_2_2 != util'language.match'object'1) && ((o11periodicTrigger_2 != o11periodicTrigger_2 || o22measureA_1_2_2 != util'language.match'object'1) && ((o11periodicTrigger_2 != o11periodicTrigger_2 || o17measureB_0_1_2 != util'language.match'object'1) && (o11periodicTrigger_2 != o11periodicTrigger_2 || o20measureA_1_1_2 != util'language.match'object'1)))))))
}
fact assertion'10 {
	(o20measureA_1_1_2 != util'language.match'object'1 || o26report_1_1_2 != o25report_0_2_2) && ((o16measureA_0_1_2 != util'language.match'object'1 || o24report_0_1_2 != o25report_0_2_2) && ((o22measureA_1_2_2 != util'language.match'object'1 || o27report_1_2_2 != o25report_0_2_2) && ((o23measureB_1_2_2 != util'language.match'object'1 || o27report_1_2_2 != o25report_0_2_2) && ((o18measureA_0_2_2 != util'language.match'object'1 || o25report_0_2_2 != o25report_0_2_2) && ((o21measureB_1_1_2 != util'language.match'object'1 || o26report_1_1_2 != o25report_0_2_2) && ((o19measureB_0_2_2 != util'language.match'object'1 || o25report_0_2_2 != o25report_0_2_2) && (o17measureB_0_1_2 != util'language.match'object'1 || o24report_0_1_2 != o25report_0_2_2)))))))
}
fact assertion'11 {
	all s: NewMeasurementType + (ChangingMeasurementType + FixMeasurementType), t: NewHost + (ChangingHost + FixHost) {
			pattern'dataflow [ s , t ] <=> (o7typeB_0_2 = s && o2hostA_0_2 = t || (o7typeB_0_2 = s && o3hostB_0_2 = t || (o9typeB_1_2 = s && o4hostA_1_2 = t || o8typeA_1_2 = s && o4hostA_1_2 = t)) || util'boolean'true = util'boolean'false)
	}
}
fact assertion'12 {
	all s: NewTrigger + (FixPeriodicTrigger + FixEventFinishedTrigger), t: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))) {
			pattern'afterS [ s , t ] <=> (o11periodicTrigger_2 = s && o19measureB_0_2_2 = t || (o11periodicTrigger_2 = s && o21measureB_1_1_2 = t || (o11periodicTrigger_2 = s && o16measureA_0_1_2 = t || (o11periodicTrigger_2 = s && o18measureA_0_2_2 = t || (o11periodicTrigger_2 = s && o23measureB_1_2_2 = t || (o11periodicTrigger_2 = s && o22measureA_1_2_2 = t || (o11periodicTrigger_2 = s && o17measureB_0_1_2 = t || o11periodicTrigger_2 = s && o20measureA_1_1_2 = t)))))) || o11periodicTrigger_2 = s && util'language.match'object'1 = t)
	}
}
fact assertion'13 {
	all s: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))), t: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))) {
			pattern'afterM [ s , t ] <=> (o20measureA_1_1_2 = s && o26report_1_1_2 = t || (o16measureA_0_1_2 = s && o24report_0_1_2 = t || (o22measureA_1_2_2 = s && o27report_1_2_2 = t || (o23measureB_1_2_2 = s && o27report_1_2_2 = t || (o18measureA_0_2_2 = s && o25report_0_2_2 = t || (o21measureB_1_1_2 = s && o26report_1_1_2 = t || (o19measureB_0_2_2 = s && o25report_0_2_2 = t || o17measureB_0_1_2 = s && o24report_0_1_2 = t)))))) || util'language.match'object'1 = s && o25report_0_2_2 = t)
	}
}
fact assertion'14 {
	all s: NewAction + (ChangingMeasure + (FixMeasure + (ChangingReport + FixReport))), t: NewPeriodicTrigger + FixPeriodicTrigger {
			patter'afterL [ s , t ] <=> (o27report_1_2_2 = s && o11periodicTrigger_2 = t || (o25report_0_2_2 = s && o11periodicTrigger_2 = t || (o24report_0_1_2 = s && o11periodicTrigger_2 = t || o26report_1_1_2 = s && o11periodicTrigger_2 = t)) || util'boolean'true = util'boolean'false)
	}
}
run { } for exactly 1 util'object , 1 Int