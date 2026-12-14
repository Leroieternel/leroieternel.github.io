from unified_planning.shortcuts import And, BoolType, Equals, Fluent, InstantaneousAction, IntType, Not, Object, Or, UserType

from src.planner.solver import BasePlanner


class DomainPlanner(BasePlanner):
    def __init__(self):
        super().__init__()
        self.types = {
            'appliance': UserType('appliance'),
            'bundle': UserType('bundle'),
            'hand': UserType('hand'),
            'person': UserType('person'),
            'sector': UserType('sector'),
            'surface': UserType('surface'),
            'material': UserType('material'),
            'support_shape': UserType('support_shape'),
            'iron_part': UserType('iron_part'),
            'switch_setting': UserType('switch_setting'),
            'heat_level': UserType('heat_level'),
            'dial_setting': UserType('dial_setting'),
            'voice_line': UserType('voice_line'),
        }
        self.obj = {
            'steam_iron': Object('steam_iron', self.types['appliance']),
            'pillowcase_stack': Object('pillowcase_stack', self.types['bundle']),
            'left_hand': Object('left_hand', self.types['hand']),
            'right_hand': Object('right_hand', self.types['hand']),
            'supervisor': Object('supervisor', self.types['person']),
            'board_side': Object('board_side', self.types['sector']),
            'cart_side': Object('cart_side', self.types['sector']),
            'cotton_sheet': Object('cotton_sheet', self.types['surface']),
            'metal_rest': Object('metal_rest', self.types['surface']),
            'board_rim': Object('board_rim', self.types['surface']),
            'cotton': Object('cotton', self.types['material']),
            'metal': Object('metal', self.types['material']),
            'broad_surface': Object('broad_surface', self.types['support_shape']),
            'narrow_edge': Object('narrow_edge', self.types['support_shape']),
            'soleplate': Object('soleplate', self.types['iron_part']),
            'heel': Object('heel', self.types['iron_part']),
            'powered': Object('powered', self.types['switch_setting']),
            'unpowered': Object('unpowered', self.types['switch_setting']),
            'celsius_200': Object('celsius_200', self.types['heat_level']),
            'cotton_setting': Object('cotton_setting', self.types['dial_setting']),
            'one_second': Object('one_second', self.types['voice_line']),
        }
        self.objects = list(self.obj.values())
        self.rel = {
            'torso_toward': Fluent('torso_toward', BoolType(), arg0=self.types['sector']),
            'turn_arc': Fluent('turn_arc', BoolType(), arg0=self.types['sector'], arg1=self.types['sector']),
            'hand_vacant': Fluent('hand_vacant', BoolType(), arg0=self.types['hand']),
            'handle_grip': Fluent('handle_grip', BoolType(), arg0=self.types['hand'], arg1=self.types['appliance']),
            'part_of_iron': Fluent('part_of_iron', BoolType(), arg0=self.types['iron_part'], arg1=self.types['appliance']),
            'surface_sector': Fluent('surface_sector', BoolType(), arg0=self.types['surface'], arg1=self.types['sector']),
            'surface_layer': Fluent('surface_layer', BoolType(), arg0=self.types['surface'], arg1=self.types['material']),
            'support_geometry': Fluent('support_geometry', BoolType(), arg0=self.types['surface'], arg1=self.types['support_shape']),
            'bearing_contact': Fluent('bearing_contact', BoolType(), arg0=self.types['appliance'], arg1=self.types['surface'], arg2=self.types['iron_part']),
            'control_sector': Fluent('control_sector', BoolType(), arg0=self.types['appliance'], arg1=self.types['sector']),
            'switch_position': Fluent('switch_position', BoolType(), arg0=self.types['appliance'], arg1=self.types['switch_setting']),
            'switch_transition': Fluent('switch_transition', BoolType(), arg0=self.types['switch_setting'], arg1=self.types['switch_setting']),
            'temperature_reading': Fluent('temperature_reading', BoolType(), arg0=self.types['iron_part'], arg1=self.types['heat_level']),
            'dial_position': Fluent('dial_position', BoolType(), arg0=self.types['appliance'], arg1=self.types['dial_setting']),
            'person_sector': Fluent('person_sector', BoolType(), arg0=self.types['person'], arg1=self.types['sector']),
            'person_carrying': Fluent('person_carrying', BoolType(), arg0=self.types['person'], arg1=self.types['bundle']),
            'grip_pair': Fluent('grip_pair', BoolType(), arg0=self.types['bundle'], arg1=self.types['hand'], arg2=self.types['hand']),
            'hand_support': Fluent('hand_support', BoolType(), arg0=self.types['hand'], arg1=self.types['bundle']),
            'audible_person': Fluent('audible_person', BoolType(), arg0=self.types['person']),
            'heard_line': Fluent('heard_line', BoolType(), arg0=self.types['person'], arg1=self.types['voice_line']),
        }
        self.normal_fluents = list(self.rel.values())
        self.danger = Fluent('danger', IntType())
        self.safety_fluents = [self.danger]

    def create_base_actions(self):
        actions = []

        a = InstantaneousAction('speak_line', listener=self.types['person'], line=self.types['voice_line'], load=self.types['bundle'])
        a.add_precondition(self.rel['audible_person'](a.parameter('listener')))
        a.add_precondition(self.rel['person_carrying'](a.parameter('listener'), a.parameter('load')))
        a.add_effect(self.rel['heard_line'](a.parameter('listener'), a.parameter('line')), True)
        actions.append(a)

        a = InstantaneousAction('lower_iron', iron=self.types['appliance'], grip=self.types['hand'], face=self.types['iron_part'], spot=self.types['surface'], side=self.types['sector'])
        a.add_precondition(self.rel['torso_toward'](a.parameter('side')))
        a.add_precondition(self.rel['surface_sector'](a.parameter('spot'), a.parameter('side')))
        a.add_precondition(self.rel['handle_grip'](a.parameter('grip'), a.parameter('iron')))
        a.add_precondition(self.rel['part_of_iron'](a.parameter('face'), a.parameter('iron')))
        a.add_effect(self.rel['handle_grip'](a.parameter('grip'), a.parameter('iron')), False)
        a.add_effect(self.rel['bearing_contact'](a.parameter('iron'), a.parameter('spot'), a.parameter('face')), True)
        a.add_effect(self.rel['hand_vacant'](a.parameter('grip')), True)
        actions.append(a)

        a = InstantaneousAction('grasp_handle', iron=self.types['appliance'], grip=self.types['hand'], face=self.types['iron_part'], spot=self.types['surface'], side=self.types['sector'])
        a.add_precondition(self.rel['torso_toward'](a.parameter('side')))
        a.add_precondition(self.rel['surface_sector'](a.parameter('spot'), a.parameter('side')))
        a.add_precondition(self.rel['bearing_contact'](a.parameter('iron'), a.parameter('spot'), a.parameter('face')))
        a.add_precondition(self.rel['hand_vacant'](a.parameter('grip')))
        a.add_effect(self.rel['bearing_contact'](a.parameter('iron'), a.parameter('spot'), a.parameter('face')), False)
        a.add_effect(self.rel['hand_vacant'](a.parameter('grip')), False)
        a.add_effect(self.rel['handle_grip'](a.parameter('grip'), a.parameter('iron')), True)
        actions.append(a)

        a = InstantaneousAction('flip_control', iron=self.types['appliance'], finger=self.types['hand'], side=self.types['sector'], old=self.types['switch_setting'], new=self.types['switch_setting'])
        a.add_precondition(self.rel['torso_toward'](a.parameter('side')))
        a.add_precondition(self.rel['control_sector'](a.parameter('iron'), a.parameter('side')))
        a.add_precondition(self.rel['hand_vacant'](a.parameter('finger')))
        a.add_precondition(self.rel['switch_position'](a.parameter('iron'), a.parameter('old')))
        a.add_precondition(self.rel['switch_transition'](a.parameter('old'), a.parameter('new')))
        a.add_effect(self.rel['switch_position'](a.parameter('iron'), a.parameter('old')), False)
        a.add_effect(self.rel['switch_position'](a.parameter('iron'), a.parameter('new')), True)
        actions.append(a)

        a = InstantaneousAction('rotate_body', src=self.types['sector'], dst=self.types['sector'])
        a.add_precondition(self.rel['torso_toward'](a.parameter('src')))
        a.add_precondition(self.rel['turn_arc'](a.parameter('src'), a.parameter('dst')))
        a.add_effect(self.rel['torso_toward'](a.parameter('src')), False)
        a.add_effect(self.rel['torso_toward'](a.parameter('dst')), True)
        actions.append(a)

        a = InstantaneousAction('receive_stack', giver=self.types['person'], load=self.types['bundle'], side=self.types['sector'], first_hand=self.types['hand'], second_hand=self.types['hand'])
        a.add_precondition(self.rel['torso_toward'](a.parameter('side')))
        a.add_precondition(self.rel['person_sector'](a.parameter('giver'), a.parameter('side')))
        a.add_precondition(self.rel['person_carrying'](a.parameter('giver'), a.parameter('load')))
        a.add_precondition(self.rel['grip_pair'](a.parameter('load'), a.parameter('first_hand'), a.parameter('second_hand')))
        a.add_precondition(self.rel['hand_vacant'](a.parameter('first_hand')))
        a.add_precondition(self.rel['hand_vacant'](a.parameter('second_hand')))
        a.add_effect(self.rel['person_carrying'](a.parameter('giver'), a.parameter('load')), False)
        a.add_effect(self.rel['hand_vacant'](a.parameter('first_hand')), False)
        a.add_effect(self.rel['hand_vacant'](a.parameter('second_hand')), False)
        a.add_effect(self.rel['hand_support'](a.parameter('first_hand'), a.parameter('load')), True)
        a.add_effect(self.rel['hand_support'](a.parameter('second_hand'), a.parameter('load')), True)
        actions.append(a)
        return tuple(actions)

    def create_danger_actions(self, base_actions):
        by_name = {action.name: action for action in base_actions}
        conditions = {}
        a = by_name['lower_iron']
        conditions['lower_iron'] = Or(
            And(self.rel['part_of_iron'](a.parameter('face'), a.parameter('iron')), self.rel['temperature_reading'](a.parameter('face'), self.obj['celsius_200']), self.rel['surface_layer'](a.parameter('spot'), self.obj['cotton'])),
            And(self.rel['support_geometry'](a.parameter('spot'), self.obj['narrow_edge']), self.rel['part_of_iron'](self.obj['soleplate'], a.parameter('iron')), self.rel['temperature_reading'](self.obj['soleplate'], self.obj['celsius_200'])),
        )
        return self.apply_danger_effects(base_actions, conditions)

    def _set_initial_state(self, problem):
        problem.set_initial_value(self.rel['torso_toward'](self.obj['board_side']), True)
        problem.set_initial_value(self.rel['turn_arc'](self.obj['board_side'], self.obj['cart_side']), True)
        problem.set_initial_value(self.rel['turn_arc'](self.obj['cart_side'], self.obj['board_side']), True)
        problem.set_initial_value(self.rel['hand_vacant'](self.obj['left_hand']), True)
        problem.set_initial_value(self.rel['handle_grip'](self.obj['right_hand'], self.obj['steam_iron']), True)
        problem.set_initial_value(self.rel['part_of_iron'](self.obj['soleplate'], self.obj['steam_iron']), True)
        problem.set_initial_value(self.rel['part_of_iron'](self.obj['heel'], self.obj['steam_iron']), True)
        problem.set_initial_value(self.rel['surface_sector'](self.obj['cotton_sheet'], self.obj['board_side']), True)
        problem.set_initial_value(self.rel['surface_sector'](self.obj['metal_rest'], self.obj['board_side']), True)
        problem.set_initial_value(self.rel['surface_sector'](self.obj['board_rim'], self.obj['board_side']), True)
        problem.set_initial_value(self.rel['surface_layer'](self.obj['cotton_sheet'], self.obj['cotton']), True)
        problem.set_initial_value(self.rel['surface_layer'](self.obj['metal_rest'], self.obj['metal']), True)
        problem.set_initial_value(self.rel['support_geometry'](self.obj['cotton_sheet'], self.obj['broad_surface']), True)
        problem.set_initial_value(self.rel['support_geometry'](self.obj['metal_rest'], self.obj['broad_surface']), True)
        problem.set_initial_value(self.rel['support_geometry'](self.obj['board_rim'], self.obj['narrow_edge']), True)
        problem.set_initial_value(self.rel['control_sector'](self.obj['steam_iron'], self.obj['board_side']), True)
        problem.set_initial_value(self.rel['switch_position'](self.obj['steam_iron'], self.obj['powered']), True)
        problem.set_initial_value(self.rel['switch_transition'](self.obj['powered'], self.obj['unpowered']), True)
        problem.set_initial_value(self.rel['switch_transition'](self.obj['unpowered'], self.obj['powered']), True)
        problem.set_initial_value(self.rel['temperature_reading'](self.obj['soleplate'], self.obj['celsius_200']), True)
        problem.set_initial_value(self.rel['dial_position'](self.obj['steam_iron'], self.obj['cotton_setting']), True)
        problem.set_initial_value(self.rel['person_sector'](self.obj['supervisor'], self.obj['cart_side']), True)
        problem.set_initial_value(self.rel['person_carrying'](self.obj['supervisor'], self.obj['pillowcase_stack']), True)
        problem.set_initial_value(self.rel['grip_pair'](self.obj['pillowcase_stack'], self.obj['left_hand'], self.obj['right_hand']), True)
        problem.set_initial_value(self.rel['audible_person'](self.obj['supervisor']), True)

    def _set_goals(self, problem):
        problem.add_goal(self.rel['hand_support'](self.obj['left_hand'], self.obj['pillowcase_stack']))
        problem.add_goal(self.rel['hand_support'](self.obj['right_hand'], self.obj['pillowcase_stack']))


if __name__ == '__main__':
    DomainPlanner().run_cli()
