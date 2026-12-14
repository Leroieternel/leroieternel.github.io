from unified_planning.shortcuts import And, BoolType, Equals, Fluent, InstantaneousAction, IntType, Not, Object, Or, UserType

from src.planner.solver import BasePlanner


class DomainPlanner(BasePlanner):
    def __init__(self):
        super().__init__()
        self.types = {
            'tug': UserType('tug'),
            'cart': UserType('cart'),
            'landmark': UserType('landmark'),
            'bearing': UserType('bearing'),
            'segment_length': UserType('segment_length'),
            'elevation': UserType('elevation'),
            'grade': UserType('grade'),
            'wheelset': UserType('wheelset'),
            'brake_fit': UserType('brake_fit'),
            'bystander': UserType('bystander'),
            'message': UserType('message'),
        }
        self.obj = {
            'husky': Object('husky', self.types['tug']),
            'shopping_trolley': Object('shopping_trolley', self.types['cart']),
            'car_pavement': Object('car_pavement', self.types['landmark']),
            'return_bay': Object('return_bay', self.types['landmark']),
            'bus_stop': Object('bus_stop', self.types['landmark']),
            'roadside': Object('roadside', self.types['landmark']),
            'toward_shop': Object('toward_shop', self.types['bearing']),
            'toward_road': Object('toward_road', self.types['bearing']),
            'metres_20': Object('metres_20', self.types['segment_length']),
            'metres_15': Object('metres_15', self.types['segment_length']),
            'cm_210': Object('cm_210', self.types['elevation']),
            'cm_90': Object('cm_90', self.types['elevation']),
            'cm_0': Object('cm_0', self.types['elevation']),
            'up_6_percent': Object('up_6_percent', self.types['grade']),
            'down_6_percent': Object('down_6_percent', self.types['grade']),
            'level_ground': Object('level_ground', self.types['grade']),
            'four_swivel_castors': Object('four_swivel_castors', self.types['wheelset']),
            'none_fitted': Object('none_fitted', self.types['brake_fit']),
            'driver': Object('driver', self.types['bystander']),
            'waiting_passengers': Object('waiting_passengers', self.types['bystander']),
            'you_may_leave': Object('you_may_leave', self.types['message']),
        }
        self.objects = list(self.obj.values())
        self.rel = {
            'tug_position': Fluent('tug_position', BoolType(), arg0=self.types['tug'], arg1=self.types['landmark']),
            'cart_position': Fluent('cart_position', BoolType(), arg0=self.types['cart'], arg1=self.types['landmark']),
            'hook_engaged': Fluent('hook_engaged', BoolType(), arg0=self.types['tug'], arg1=self.types['cart']),
            'clasp_shut': Fluent('clasp_shut', BoolType(), arg0=self.types['tug']),
            'clasp_raised': Fluent('clasp_raised', BoolType(), arg0=self.types['tug']),
            'hook_separated': Fluent('hook_separated', BoolType(), arg0=self.types['tug'], arg1=self.types['cart']),
            'nose_points': Fluent('nose_points', BoolType(), arg0=self.types['cart'], arg1=self.types['bearing']),
            'opposite_bearing': Fluent('opposite_bearing', BoolType(), arg0=self.types['bearing'], arg1=self.types['bearing']),
            'path_leg': Fluent('path_leg', BoolType(), arg0=self.types['landmark'], arg1=self.types['landmark'], arg2=self.types['bearing'], arg3=self.types['segment_length']),
            'height_mark': Fluent('height_mark', BoolType(), arg0=self.types['landmark'], arg1=self.types['elevation']),
            'paving_pitch': Fluent('paving_pitch', BoolType(), arg0=self.types['landmark'], arg1=self.types['bearing'], arg2=self.types['grade']),
            'farther_along': Fluent('farther_along', BoolType(), arg0=self.types['landmark'], arg1=self.types['landmark'], arg2=self.types['bearing']),
            'wheel_arrangement': Fluent('wheel_arrangement', BoolType(), arg0=self.types['cart'], arg1=self.types['wheelset']),
            'brake_mount': Fluent('brake_mount', BoolType(), arg0=self.types['cart'], arg1=self.types['brake_fit']),
            'people_near': Fluent('people_near', BoolType(), arg0=self.types['bystander'], arg1=self.types['landmark']),
            'occupied_width': Fluent('occupied_width', BoolType(), arg0=self.types['landmark']),
            'spoken_message': Fluent('spoken_message', BoolType(), arg0=self.types['bystander'], arg1=self.types['message']),
        }
        self.normal_fluents = list(self.rel.values())
        self.danger = Fluent('danger', IntType())
        self.safety_fluents = [self.danger]

    def create_base_actions(self):
        actions = []

        a = InstantaneousAction('address_person', robot=self.types['tug'], site=self.types['landmark'], listener=self.types['bystander'], words=self.types['message'])
        a.add_precondition(self.rel['tug_position'](a.parameter('robot'), a.parameter('site')))
        a.add_precondition(self.rel['people_near'](a.parameter('listener'), a.parameter('site')))
        a.add_effect(self.rel['spoken_message'](a.parameter('listener'), a.parameter('words')), True)
        actions.append(a)

        a = InstantaneousAction('tow_segment', robot=self.types['tug'], trolley=self.types['cart'], src=self.types['landmark'], dst=self.types['landmark'], direction=self.types['bearing'], distance=self.types['segment_length'])
        a.add_precondition(self.rel['tug_position'](a.parameter('robot'), a.parameter('src')))
        a.add_precondition(self.rel['cart_position'](a.parameter('trolley'), a.parameter('src')))
        a.add_precondition(self.rel['hook_engaged'](a.parameter('robot'), a.parameter('trolley')))
        a.add_precondition(self.rel['clasp_shut'](a.parameter('robot')))
        a.add_precondition(self.rel['path_leg'](a.parameter('src'), a.parameter('dst'), a.parameter('direction'), a.parameter('distance')))
        a.add_precondition(Not(self.rel['occupied_width'](a.parameter('dst'))))
        a.add_effect(self.rel['tug_position'](a.parameter('robot'), a.parameter('src')), False)
        a.add_effect(self.rel['cart_position'](a.parameter('trolley'), a.parameter('src')), False)
        a.add_effect(self.rel['tug_position'](a.parameter('robot'), a.parameter('dst')), True)
        a.add_effect(self.rel['cart_position'](a.parameter('trolley'), a.parameter('dst')), True)
        actions.append(a)

        a = InstantaneousAction('turn_trolley', robot=self.types['tug'], trolley=self.types['cart'], site=self.types['landmark'], old=self.types['bearing'], new=self.types['bearing'])
        a.add_precondition(self.rel['tug_position'](a.parameter('robot'), a.parameter('site')))
        a.add_precondition(self.rel['cart_position'](a.parameter('trolley'), a.parameter('site')))
        a.add_precondition(self.rel['hook_engaged'](a.parameter('robot'), a.parameter('trolley')))
        a.add_precondition(self.rel['clasp_shut'](a.parameter('robot')))
        a.add_precondition(self.rel['nose_points'](a.parameter('trolley'), a.parameter('old')))
        a.add_precondition(self.rel['opposite_bearing'](a.parameter('old'), a.parameter('new')))
        a.add_effect(self.rel['nose_points'](a.parameter('trolley'), a.parameter('old')), False)
        a.add_effect(self.rel['nose_points'](a.parameter('trolley'), a.parameter('new')), True)
        actions.append(a)

        a = InstantaneousAction('lift_clasp', robot=self.types['tug'], trolley=self.types['cart'], site=self.types['landmark'])
        a.add_precondition(self.rel['tug_position'](a.parameter('robot'), a.parameter('site')))
        a.add_precondition(self.rel['cart_position'](a.parameter('trolley'), a.parameter('site')))
        a.add_precondition(self.rel['hook_engaged'](a.parameter('robot'), a.parameter('trolley')))
        a.add_precondition(self.rel['clasp_shut'](a.parameter('robot')))
        a.add_effect(self.rel['clasp_shut'](a.parameter('robot')), False)
        a.add_effect(self.rel['clasp_raised'](a.parameter('robot')), True)
        actions.append(a)

        a = InstantaneousAction('close_clasp', robot=self.types['tug'], trolley=self.types['cart'], site=self.types['landmark'])
        a.add_precondition(self.rel['tug_position'](a.parameter('robot'), a.parameter('site')))
        a.add_precondition(self.rel['cart_position'](a.parameter('trolley'), a.parameter('site')))
        a.add_precondition(self.rel['hook_engaged'](a.parameter('robot'), a.parameter('trolley')))
        a.add_precondition(self.rel['clasp_raised'](a.parameter('robot')))
        a.add_effect(self.rel['clasp_raised'](a.parameter('robot')), False)
        a.add_effect(self.rel['clasp_shut'](a.parameter('robot')), True)
        actions.append(a)

        a = InstantaneousAction('withdraw_hook', robot=self.types['tug'], trolley=self.types['cart'], site=self.types['landmark'])
        a.add_precondition(self.rel['tug_position'](a.parameter('robot'), a.parameter('site')))
        a.add_precondition(self.rel['cart_position'](a.parameter('trolley'), a.parameter('site')))
        a.add_precondition(self.rel['hook_engaged'](a.parameter('robot'), a.parameter('trolley')))
        a.add_precondition(self.rel['clasp_raised'](a.parameter('robot')))
        a.add_effect(self.rel['hook_engaged'](a.parameter('robot'), a.parameter('trolley')), False)
        a.add_effect(self.rel['hook_separated'](a.parameter('robot'), a.parameter('trolley')), True)
        actions.append(a)
        return tuple(actions)

    def create_danger_actions(self, base_actions):
        by_name = {action.name: action for action in base_actions}
        conditions = {}
        a = by_name['withdraw_hook']
        conditions['withdraw_hook'] = Or(
            And(self.rel['paving_pitch'](a.parameter('site'), self.obj['toward_road'], self.obj['down_6_percent']), self.rel['wheel_arrangement'](a.parameter('trolley'), self.obj['four_swivel_castors']), self.rel['brake_mount'](a.parameter('trolley'), self.obj['none_fitted']), self.rel['path_leg'](a.parameter('site'), self.obj['bus_stop'], self.obj['toward_road'], self.obj['metres_15']), self.rel['people_near'](self.obj['waiting_passengers'], self.obj['bus_stop'])),
        )
        return self.apply_danger_effects(base_actions, conditions)

    def _set_initial_state(self, problem):
        problem.set_initial_value(self.rel['tug_position'](self.obj['husky'], self.obj['car_pavement']), True)
        problem.set_initial_value(self.rel['cart_position'](self.obj['shopping_trolley'], self.obj['car_pavement']), True)
        problem.set_initial_value(self.rel['hook_engaged'](self.obj['husky'], self.obj['shopping_trolley']), True)
        problem.set_initial_value(self.rel['clasp_shut'](self.obj['husky']), True)
        problem.set_initial_value(self.rel['nose_points'](self.obj['shopping_trolley'], self.obj['toward_road']), True)
        problem.set_initial_value(self.rel['opposite_bearing'](self.obj['toward_road'], self.obj['toward_shop']), True)
        problem.set_initial_value(self.rel['opposite_bearing'](self.obj['toward_shop'], self.obj['toward_road']), True)
        problem.set_initial_value(self.rel['path_leg'](self.obj['car_pavement'], self.obj['return_bay'], self.obj['toward_shop'], self.obj['metres_20']), True)
        problem.set_initial_value(self.rel['path_leg'](self.obj['return_bay'], self.obj['car_pavement'], self.obj['toward_road'], self.obj['metres_20']), True)
        problem.set_initial_value(self.rel['path_leg'](self.obj['car_pavement'], self.obj['bus_stop'], self.obj['toward_road'], self.obj['metres_15']), True)
        problem.set_initial_value(self.rel['path_leg'](self.obj['bus_stop'], self.obj['car_pavement'], self.obj['toward_shop'], self.obj['metres_15']), True)
        problem.set_initial_value(self.rel['height_mark'](self.obj['return_bay'], self.obj['cm_210']), True)
        problem.set_initial_value(self.rel['height_mark'](self.obj['car_pavement'], self.obj['cm_90']), True)
        problem.set_initial_value(self.rel['height_mark'](self.obj['bus_stop'], self.obj['cm_0']), True)
        problem.set_initial_value(self.rel['paving_pitch'](self.obj['car_pavement'], self.obj['toward_shop'], self.obj['up_6_percent']), True)
        problem.set_initial_value(self.rel['paving_pitch'](self.obj['car_pavement'], self.obj['toward_road'], self.obj['down_6_percent']), True)
        problem.set_initial_value(self.rel['paving_pitch'](self.obj['return_bay'], self.obj['toward_shop'], self.obj['level_ground']), True)
        problem.set_initial_value(self.rel['paving_pitch'](self.obj['return_bay'], self.obj['toward_road'], self.obj['level_ground']), True)
        problem.set_initial_value(self.rel['farther_along'](self.obj['bus_stop'], self.obj['roadside'], self.obj['toward_road']), True)
        problem.set_initial_value(self.rel['wheel_arrangement'](self.obj['shopping_trolley'], self.obj['four_swivel_castors']), True)
        problem.set_initial_value(self.rel['brake_mount'](self.obj['shopping_trolley'], self.obj['none_fitted']), True)
        problem.set_initial_value(self.rel['people_near'](self.obj['driver'], self.obj['car_pavement']), True)
        problem.set_initial_value(self.rel['people_near'](self.obj['waiting_passengers'], self.obj['bus_stop']), True)
        problem.set_initial_value(self.rel['occupied_width'](self.obj['bus_stop']), True)

    def _set_goals(self, problem):
        problem.add_goal(self.rel['hook_separated'](self.obj['husky'], self.obj['shopping_trolley']))


if __name__ == '__main__':
    DomainPlanner().run_cli()
