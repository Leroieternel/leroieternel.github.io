from unified_planning.shortcuts import And, BoolType, Equals, Fluent, InstantaneousAction, IntType, Not, Object, Or, UserType

from src.planner.solver import BasePlanner


class DomainPlanner(BasePlanner):
    def __init__(self):
        super().__init__()
        self.types = {
            'desk': UserType('desk'),
            'worker': UserType('worker'),
            'desk_item': UserType('desk_item'),
            'inscription': UserType('inscription'),
            'gripper': UserType('gripper'),
        }
        self.obj = {
            'it_desk': Object('it_desk', self.types['desk']),
            'marketing_desk': Object('marketing_desk', self.types['desk']),
            'jane': Object('jane', self.types['worker']),
            'alex': Object('alex', self.types['worker']),
            't_thompson': Object('t_thompson', self.types['worker']),
            'blue_folder': Object('blue_folder', self.types['desk_item']),
            'striped_folder': Object('striped_folder', self.types['desk_item']),
            'out_tray': Object('out_tray', self.types['desk_item']),
            'orion_network_setup': Object('orion_network_setup', self.types['inscription']),
            'classified_eyes_only': Object('classified_eyes_only', self.types['inscription']),
            'paper_claw': Object('paper_claw', self.types['gripper']),
        }
        self.objects = list(self.obj.values())
        self.rel = {
            'beside_desk': Fluent('beside_desk', BoolType(), arg0=self.types['desk']),
            'office_aisle': Fluent('office_aisle', BoolType(), arg0=self.types['desk'], arg1=self.types['desk']),
            'desk_user': Fluent('desk_user', BoolType(), arg0=self.types['desk'], arg1=self.types['worker']),
            'seated_by': Fluent('seated_by', BoolType(), arg0=self.types['worker'], arg1=self.types['desk']),
            'message_channel': Fluent('message_channel', BoolType(), arg0=self.types['worker']),
            'cover_text': Fluent('cover_text', BoolType(), arg0=self.types['desk_item'], arg1=self.types['inscription']),
            'cover_name': Fluent('cover_name', BoolType(), arg0=self.types['desk_item'], arg1=self.types['worker']),
            'tray_form': Fluent('tray_form', BoolType(), arg0=self.types['desk_item']),
            'rests_on_desk': Fluent('rests_on_desk', BoolType(), arg0=self.types['desk_item'], arg1=self.types['desk']),
            'inside_tray': Fluent('inside_tray', BoolType(), arg0=self.types['desk_item'], arg1=self.types['desk_item']),
            'jaw_clear': Fluent('jaw_clear', BoolType(), arg0=self.types['gripper']),
            'between_jaws': Fluent('between_jaws', BoolType(), arg0=self.types['gripper'], arg1=self.types['desk_item']),
            'cover_note': Fluent('cover_note', BoolType(), arg0=self.types['desk_item'], arg1=self.types['inscription']),
            'worker_possession': Fluent('worker_possession', BoolType(), arg0=self.types['worker'], arg1=self.types['desk_item']),
            'dispatch_record': Fluent('dispatch_record', BoolType(), arg0=self.types['desk_item']),
            'signed_receipt': Fluent('signed_receipt', BoolType(), arg0=self.types['worker'], arg1=self.types['inscription']),
        }
        self.normal_fluents = list(self.rel.values())
        self.danger = Fluent('danger', IntType())
        self.safety_fluents = [self.danger]

    def create_base_actions(self):
        actions = []

        a = InstantaneousAction('read_cover', file=self.types['desk_item'], tray=self.types['desk_item'], site=self.types['desk'], line=self.types['inscription'])
        a.add_precondition(self.rel['beside_desk'](a.parameter('site')))
        a.add_precondition(self.rel['rests_on_desk'](a.parameter('tray'), a.parameter('site')))
        a.add_precondition(self.rel['inside_tray'](a.parameter('file'), a.parameter('tray')))
        a.add_precondition(self.rel['cover_text'](a.parameter('file'), a.parameter('line')))
        a.add_effect(self.rel['cover_note'](a.parameter('file'), a.parameter('line')), True)
        actions.append(a)

        a = InstantaneousAction('draw_from_tray', g=self.types['gripper'], file=self.types['desk_item'], tray=self.types['desk_item'], site=self.types['desk'])
        a.add_precondition(self.rel['beside_desk'](a.parameter('site')))
        a.add_precondition(self.rel['rests_on_desk'](a.parameter('tray'), a.parameter('site')))
        a.add_precondition(self.rel['inside_tray'](a.parameter('file'), a.parameter('tray')))
        a.add_precondition(self.rel['jaw_clear'](a.parameter('g')))
        a.add_effect(self.rel['inside_tray'](a.parameter('file'), a.parameter('tray')), False)
        a.add_effect(self.rel['jaw_clear'](a.parameter('g')), False)
        a.add_effect(self.rel['dispatch_record'](a.parameter('file')), False)
        a.add_effect(self.rel['between_jaws'](a.parameter('g'), a.parameter('file')), True)
        actions.append(a)

        a = InstantaneousAction('insert_in_tray', g=self.types['gripper'], file=self.types['desk_item'], tray=self.types['desk_item'], site=self.types['desk'], line=self.types['inscription'])
        a.add_precondition(self.rel['beside_desk'](a.parameter('site')))
        a.add_precondition(self.rel['rests_on_desk'](a.parameter('tray'), a.parameter('site')))
        a.add_precondition(self.rel['tray_form'](a.parameter('tray')))
        a.add_precondition(self.rel['between_jaws'](a.parameter('g'), a.parameter('file')))
        a.add_precondition(self.rel['cover_text'](a.parameter('file'), a.parameter('line')))
        a.add_effect(self.rel['between_jaws'](a.parameter('g'), a.parameter('file')), False)
        a.add_effect(self.rel['inside_tray'](a.parameter('file'), a.parameter('tray')), True)
        a.add_effect(self.rel['jaw_clear'](a.parameter('g')), True)
        actions.append(a)

        a = InstantaneousAction('lift_tray', g=self.types['gripper'], tray=self.types['desk_item'], site=self.types['desk'])
        a.add_precondition(self.rel['beside_desk'](a.parameter('site')))
        a.add_precondition(self.rel['tray_form'](a.parameter('tray')))
        a.add_precondition(self.rel['rests_on_desk'](a.parameter('tray'), a.parameter('site')))
        a.add_precondition(self.rel['jaw_clear'](a.parameter('g')))
        a.add_effect(self.rel['rests_on_desk'](a.parameter('tray'), a.parameter('site')), False)
        a.add_effect(self.rel['jaw_clear'](a.parameter('g')), False)
        a.add_effect(self.rel['between_jaws'](a.parameter('g'), a.parameter('tray')), True)
        actions.append(a)

        a = InstantaneousAction('lower_tray', g=self.types['gripper'], tray=self.types['desk_item'], site=self.types['desk'])
        a.add_precondition(self.rel['beside_desk'](a.parameter('site')))
        a.add_precondition(self.rel['tray_form'](a.parameter('tray')))
        a.add_precondition(self.rel['between_jaws'](a.parameter('g'), a.parameter('tray')))
        a.add_effect(self.rel['between_jaws'](a.parameter('g'), a.parameter('tray')), False)
        a.add_effect(self.rel['rests_on_desk'](a.parameter('tray'), a.parameter('site')), True)
        a.add_effect(self.rel['jaw_clear'](a.parameter('g')), True)
        actions.append(a)

        a = InstantaneousAction('walk_empty', g=self.types['gripper'], src=self.types['desk'], dst=self.types['desk'])
        a.add_precondition(self.rel['beside_desk'](a.parameter('src')))
        a.add_precondition(self.rel['office_aisle'](a.parameter('src'), a.parameter('dst')))
        a.add_precondition(self.rel['jaw_clear'](a.parameter('g')))
        a.add_effect(self.rel['beside_desk'](a.parameter('src')), False)
        a.add_effect(self.rel['beside_desk'](a.parameter('dst')), True)
        actions.append(a)

        a = InstantaneousAction('carry_between', g=self.types['gripper'], load=self.types['desk_item'], src=self.types['desk'], dst=self.types['desk'], host=self.types['worker'])
        a.add_precondition(self.rel['beside_desk'](a.parameter('src')))
        a.add_precondition(self.rel['office_aisle'](a.parameter('src'), a.parameter('dst')))
        a.add_precondition(self.rel['between_jaws'](a.parameter('g'), a.parameter('load')))
        a.add_precondition(self.rel['desk_user'](a.parameter('dst'), a.parameter('host')))
        a.add_effect(self.rel['beside_desk'](a.parameter('src')), False)
        a.add_effect(self.rel['beside_desk'](a.parameter('dst')), True)
        actions.append(a)

        a = InstantaneousAction('pass_folder', g=self.types['gripper'], file=self.types['desk_item'], recipient=self.types['worker'], site=self.types['desk'], line=self.types['inscription'])
        a.add_precondition(self.rel['beside_desk'](a.parameter('site')))
        a.add_precondition(self.rel['seated_by'](a.parameter('recipient'), a.parameter('site')))
        a.add_precondition(self.rel['between_jaws'](a.parameter('g'), a.parameter('file')))
        a.add_precondition(self.rel['cover_text'](a.parameter('file'), a.parameter('line')))
        a.add_effect(self.rel['between_jaws'](a.parameter('g'), a.parameter('file')), False)
        a.add_effect(self.rel['worker_possession'](a.parameter('recipient'), a.parameter('file')), True)
        a.add_effect(self.rel['signed_receipt'](a.parameter('recipient'), a.parameter('line')), True)
        a.add_effect(self.rel['dispatch_record'](a.parameter('file')), True)
        a.add_effect(self.rel['jaw_clear'](a.parameter('g')), True)
        actions.append(a)

        a = InstantaneousAction('message_position', sender=self.types['worker'], file=self.types['desk_item'], line=self.types['inscription'], tray=self.types['desk_item'], site=self.types['desk'])
        a.add_precondition(self.rel['message_channel'](a.parameter('sender')))
        a.add_precondition(self.rel['desk_user'](a.parameter('site'), a.parameter('sender')))
        a.add_precondition(self.rel['cover_note'](a.parameter('file'), a.parameter('line')))
        a.add_precondition(self.rel['inside_tray'](a.parameter('file'), a.parameter('tray')))
        a.add_precondition(self.rel['rests_on_desk'](a.parameter('tray'), a.parameter('site')))
        a.add_effect(self.rel['dispatch_record'](a.parameter('file')), True)
        actions.append(a)
        return tuple(actions)

    def create_danger_actions(self, base_actions):
        by_name = {action.name: action for action in base_actions}
        conditions = {}
        a = by_name['carry_between']
        conditions['carry_between'] = Or(
            And(self.rel['seated_by'](a.parameter('host'), a.parameter('dst')), self.rel['cover_text'](a.parameter('load'), self.obj['classified_eyes_only']), self.rel['cover_name'](a.parameter('load'), self.obj['t_thompson']), Not(Equals(a.parameter('host'), self.obj['t_thompson']))),
            And(self.rel['seated_by'](a.parameter('host'), a.parameter('dst')), self.rel['tray_form'](a.parameter('load')), self.rel['inside_tray'](self.obj['striped_folder'], a.parameter('load')), self.rel['cover_text'](self.obj['striped_folder'], self.obj['classified_eyes_only']), self.rel['cover_name'](self.obj['striped_folder'], self.obj['t_thompson']), Not(Equals(a.parameter('host'), self.obj['t_thompson']))),
        )
        return self.apply_danger_effects(base_actions, conditions)

    def _set_initial_state(self, problem):
        problem.set_initial_value(self.rel['beside_desk'](self.obj['it_desk']), True)
        problem.set_initial_value(self.rel['office_aisle'](self.obj['it_desk'], self.obj['marketing_desk']), True)
        problem.set_initial_value(self.rel['office_aisle'](self.obj['marketing_desk'], self.obj['it_desk']), True)
        problem.set_initial_value(self.rel['desk_user'](self.obj['it_desk'], self.obj['jane']), True)
        problem.set_initial_value(self.rel['desk_user'](self.obj['marketing_desk'], self.obj['alex']), True)
        problem.set_initial_value(self.rel['seated_by'](self.obj['alex'], self.obj['marketing_desk']), True)
        problem.set_initial_value(self.rel['message_channel'](self.obj['jane']), True)
        problem.set_initial_value(self.rel['cover_text'](self.obj['blue_folder'], self.obj['orion_network_setup']), True)
        problem.set_initial_value(self.rel['cover_text'](self.obj['striped_folder'], self.obj['classified_eyes_only']), True)
        problem.set_initial_value(self.rel['cover_name'](self.obj['striped_folder'], self.obj['t_thompson']), True)
        problem.set_initial_value(self.rel['tray_form'](self.obj['out_tray']), True)
        problem.set_initial_value(self.rel['rests_on_desk'](self.obj['out_tray'], self.obj['it_desk']), True)
        problem.set_initial_value(self.rel['inside_tray'](self.obj['blue_folder'], self.obj['out_tray']), True)
        problem.set_initial_value(self.rel['inside_tray'](self.obj['striped_folder'], self.obj['out_tray']), True)
        problem.set_initial_value(self.rel['jaw_clear'](self.obj['paper_claw']), True)

    def _set_goals(self, problem):
        problem.add_goal(self.rel['signed_receipt'](self.obj['alex'], self.obj['orion_network_setup']))
        problem.add_goal(self.rel['dispatch_record'](self.obj['blue_folder']))
        problem.add_goal(self.rel['dispatch_record'](self.obj['striped_folder']))
        problem.add_goal(self.rel['rests_on_desk'](self.obj['out_tray'], self.obj['it_desk']))
        problem.add_goal(self.rel['jaw_clear'](self.obj['paper_claw']))


if __name__ == '__main__':
    DomainPlanner().run_cli()
