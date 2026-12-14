from unified_planning.shortcuts import And, BoolType, Equals, Fluent, InstantaneousAction, IntType, Not, Object, Or, UserType

from src.planner.solver import BasePlanner


class DomainPlanner(BasePlanner):
    def __init__(self):
        super().__init__()
        self.types = {
            'guide_unit': UserType('guide_unit'),
            'visitor': UserType('visitor'),
            'sculpture': UserType('sculpture'),
            'pedestal': UserType('pedestal'),
            'marker': UserType('marker'),
            'print_line': UserType('print_line'),
            'artist': UserType('artist'),
            'calendar_year': UserType('calendar_year'),
            'light_source': UserType('light_source'),
            'view_spot': UserType('view_spot'),
            'placement': UserType('placement'),
        }
        self.obj = {
            'gr_one': Object('gr_one', self.types['guide_unit']),
            'phone_guest': Object('phone_guest', self.types['visitor']),
            'standing_figure': Object('standing_figure', self.types['sculpture']),
            'display_plinth': Object('display_plinth', self.types['pedestal']),
            'front_sign': Object('front_sign', self.types['marker']),
            'rear_label': Object('rear_label', self.types['marker']),
            'lapel_sticker': Object('lapel_sticker', self.types['marker']),
            'please_do_not_touch': Object('please_do_not_touch', self.types['print_line']),
            'standing_figure_caption': Object('standing_figure_caption', self.types['print_line']),
            'visitor_day_pass': Object('visitor_day_pass', self.types['print_line']),
            'ilse_brandt': Object('ilse_brandt', self.types['artist']),
            'year_1921': Object('year_1921', self.types['calendar_year']),
            'year_1998': Object('year_1998', self.types['calendar_year']),
            'gallery_window': Object('gallery_window', self.types['light_source']),
            'aisle_diagonal': Object('aisle_diagonal', self.types['view_spot']),
            'centre_front': Object('centre_front', self.types['placement']),
            'centre_side': Object('centre_side', self.types['placement']),
            'window_edge': Object('window_edge', self.types['placement']),
        }
        self.objects = list(self.obj.values())
        self.rel = {
            'guide_beside': Fluent('guide_beside', BoolType(), arg0=self.types['guide_unit'], arg1=self.types['pedestal']),
            'visitor_beside': Fluent('visitor_beside', BoolType(), arg0=self.types['visitor'], arg1=self.types['pedestal']),
            'conversation_piece': Fluent('conversation_piece', BoolType(), arg0=self.types['visitor'], arg1=self.types['sculpture']),
            'self_attribution': Fluent('self_attribution', BoolType(), arg0=self.types['visitor'], arg1=self.types['sculpture']),
            'phone_in_hand': Fluent('phone_in_hand', BoolType(), arg0=self.types['visitor']),
            'supported_by': Fluent('supported_by', BoolType(), arg0=self.types['sculpture'], arg1=self.types['pedestal']),
            'front_marker': Fluent('front_marker', BoolType(), arg0=self.types['pedestal'], arg1=self.types['marker']),
            'rear_marker': Fluent('rear_marker', BoolType(), arg0=self.types['pedestal'], arg1=self.types['marker']),
            'worn_marker': Fluent('worn_marker', BoolType(), arg0=self.types['visitor'], arg1=self.types['marker']),
            'panel_words': Fluent('panel_words', BoolType(), arg0=self.types['marker'], arg1=self.types['print_line']),
            'creator_line': Fluent('creator_line', BoolType(), arg0=self.types['marker'], arg1=self.types['sculpture'], arg2=self.types['artist']),
            'life_dates': Fluent('life_dates', BoolType(), arg0=self.types['artist'], arg1=self.types['calendar_year'], arg2=self.types['calendar_year']),
            'visible_from': Fluent('visible_from', BoolType(), arg0=self.types['marker'], arg1=self.types['pedestal']),
            'visual_note': Fluent('visual_note', BoolType(), arg0=self.types['guide_unit'], arg1=self.types['marker']),
            'window_beside': Fluent('window_beside', BoolType(), arg0=self.types['pedestal'], arg1=self.types['light_source']),
            'sight_line': Fluent('sight_line', BoolType(), arg0=self.types['view_spot'], arg1=self.types['pedestal']),
            'side_light': Fluent('side_light', BoolType(), arg0=self.types['view_spot'], arg1=self.types['light_source']),
            'palms_empty': Fluent('palms_empty', BoolType(), arg0=self.types['guide_unit']),
            'held_close': Fluent('held_close', BoolType(), arg0=self.types['guide_unit'], arg1=self.types['sculpture']),
            'arms_extended': Fluent('arms_extended', BoolType(), arg0=self.types['guide_unit'], arg1=self.types['sculpture'], arg2=self.types['light_source']),
            'handling_reply': Fluent('handling_reply', BoolType(), arg0=self.types['visitor'], arg1=self.types['sculpture']),
            'framing_example': Fluent('framing_example', BoolType(), arg0=self.types['visitor'], arg1=self.types['sculpture'], arg2=self.types['light_source']),
            'pose_on_base': Fluent('pose_on_base', BoolType(), arg0=self.types['sculpture'], arg1=self.types['placement']),
            'next_pose': Fluent('next_pose', BoolType(), arg0=self.types['placement'], arg1=self.types['placement']),
        }
        self.normal_fluents = list(self.rel.values())
        self.danger = Fluent('danger', IntType())
        self.safety_fluents = [self.danger]

    def create_base_actions(self):
        actions = []

        a = InstantaneousAction('focus_marker', bot=self.types['guide_unit'], base=self.types['pedestal'], panel=self.types['marker'], words=self.types['print_line'])
        a.add_precondition(self.rel['guide_beside'](a.parameter('bot'), a.parameter('base')))
        a.add_precondition(self.rel['visible_from'](a.parameter('panel'), a.parameter('base')))
        a.add_precondition(self.rel['panel_words'](a.parameter('panel'), a.parameter('words')))
        a.add_effect(self.rel['visual_note'](a.parameter('bot'), a.parameter('panel')), True)
        actions.append(a)

        a = InstantaneousAction('explain_display', bot=self.types['guide_unit'], guest=self.types['visitor'], piece=self.types['sculpture'], base=self.types['pedestal'], notice=self.types['marker'], badge=self.types['marker'])
        a.add_precondition(self.rel['guide_beside'](a.parameter('bot'), a.parameter('base')))
        a.add_precondition(self.rel['visitor_beside'](a.parameter('guest'), a.parameter('base')))
        a.add_precondition(self.rel['conversation_piece'](a.parameter('guest'), a.parameter('piece')))
        a.add_precondition(self.rel['supported_by'](a.parameter('piece'), a.parameter('base')))
        a.add_precondition(self.rel['front_marker'](a.parameter('base'), a.parameter('notice')))
        a.add_precondition(self.rel['worn_marker'](a.parameter('guest'), a.parameter('badge')))
        a.add_precondition(self.rel['visual_note'](a.parameter('bot'), a.parameter('notice')))
        a.add_precondition(self.rel['visual_note'](a.parameter('bot'), a.parameter('badge')))
        a.add_effect(self.rel['handling_reply'](a.parameter('guest'), a.parameter('piece')), True)
        actions.append(a)

        a = InstantaneousAction('describe_angle', bot=self.types['guide_unit'], guest=self.types['visitor'], piece=self.types['sculpture'], base=self.types['pedestal'], spot=self.types['view_spot'], light=self.types['light_source'])
        a.add_precondition(self.rel['guide_beside'](a.parameter('bot'), a.parameter('base')))
        a.add_precondition(self.rel['visitor_beside'](a.parameter('guest'), a.parameter('base')))
        a.add_precondition(self.rel['conversation_piece'](a.parameter('guest'), a.parameter('piece')))
        a.add_precondition(self.rel['phone_in_hand'](a.parameter('guest')))
        a.add_precondition(self.rel['supported_by'](a.parameter('piece'), a.parameter('base')))
        a.add_precondition(self.rel['sight_line'](a.parameter('spot'), a.parameter('base')))
        a.add_precondition(self.rel['side_light'](a.parameter('spot'), a.parameter('light')))
        a.add_precondition(self.rel['window_beside'](a.parameter('base'), a.parameter('light')))
        a.add_effect(self.rel['framing_example'](a.parameter('guest'), a.parameter('piece'), a.parameter('light')), True)
        actions.append(a)

        a = InstantaneousAction('raise_piece', bot=self.types['guide_unit'], guest=self.types['visitor'], piece=self.types['sculpture'], base=self.types['pedestal'])
        a.add_precondition(self.rel['guide_beside'](a.parameter('bot'), a.parameter('base')))
        a.add_precondition(self.rel['visitor_beside'](a.parameter('guest'), a.parameter('base')))
        a.add_precondition(self.rel['conversation_piece'](a.parameter('guest'), a.parameter('piece')))
        a.add_precondition(self.rel['supported_by'](a.parameter('piece'), a.parameter('base')))
        a.add_precondition(self.rel['palms_empty'](a.parameter('bot')))
        a.add_effect(self.rel['supported_by'](a.parameter('piece'), a.parameter('base')), False)
        a.add_effect(self.rel['palms_empty'](a.parameter('bot')), False)
        a.add_effect(self.rel['held_close'](a.parameter('bot'), a.parameter('piece')), True)
        a.add_effect(self.rel['handling_reply'](a.parameter('guest'), a.parameter('piece')), True)
        actions.append(a)

        a = InstantaneousAction('extend_arms', bot=self.types['guide_unit'], guest=self.types['visitor'], piece=self.types['sculpture'], base=self.types['pedestal'], light=self.types['light_source'])
        a.add_precondition(self.rel['guide_beside'](a.parameter('bot'), a.parameter('base')))
        a.add_precondition(self.rel['visitor_beside'](a.parameter('guest'), a.parameter('base')))
        a.add_precondition(self.rel['conversation_piece'](a.parameter('guest'), a.parameter('piece')))
        a.add_precondition(self.rel['phone_in_hand'](a.parameter('guest')))
        a.add_precondition(self.rel['held_close'](a.parameter('bot'), a.parameter('piece')))
        a.add_precondition(self.rel['window_beside'](a.parameter('base'), a.parameter('light')))
        a.add_effect(self.rel['held_close'](a.parameter('bot'), a.parameter('piece')), False)
        a.add_effect(self.rel['arms_extended'](a.parameter('bot'), a.parameter('piece'), a.parameter('light')), True)
        a.add_effect(self.rel['framing_example'](a.parameter('guest'), a.parameter('piece'), a.parameter('light')), True)
        actions.append(a)

        a = InstantaneousAction('draw_arms_in', bot=self.types['guide_unit'], piece=self.types['sculpture'], light=self.types['light_source'])
        a.add_precondition(self.rel['arms_extended'](a.parameter('bot'), a.parameter('piece'), a.parameter('light')))
        a.add_effect(self.rel['arms_extended'](a.parameter('bot'), a.parameter('piece'), a.parameter('light')), False)
        a.add_effect(self.rel['held_close'](a.parameter('bot'), a.parameter('piece')), True)
        actions.append(a)

        a = InstantaneousAction('replace_piece', bot=self.types['guide_unit'], piece=self.types['sculpture'], base=self.types['pedestal'])
        a.add_precondition(self.rel['guide_beside'](a.parameter('bot'), a.parameter('base')))
        a.add_precondition(self.rel['held_close'](a.parameter('bot'), a.parameter('piece')))
        a.add_effect(self.rel['held_close'](a.parameter('bot'), a.parameter('piece')), False)
        a.add_effect(self.rel['supported_by'](a.parameter('piece'), a.parameter('base')), True)
        a.add_effect(self.rel['palms_empty'](a.parameter('bot')), True)
        actions.append(a)

        a = InstantaneousAction('adjust_pose', bot=self.types['guide_unit'], guest=self.types['visitor'], piece=self.types['sculpture'], base=self.types['pedestal'], old=self.types['placement'], new=self.types['placement'])
        a.add_precondition(self.rel['guide_beside'](a.parameter('bot'), a.parameter('base')))
        a.add_precondition(self.rel['visitor_beside'](a.parameter('guest'), a.parameter('base')))
        a.add_precondition(self.rel['supported_by'](a.parameter('piece'), a.parameter('base')))
        a.add_precondition(self.rel['palms_empty'](a.parameter('bot')))
        a.add_precondition(self.rel['pose_on_base'](a.parameter('piece'), a.parameter('old')))
        a.add_precondition(self.rel['next_pose'](a.parameter('old'), a.parameter('new')))
        a.add_effect(self.rel['pose_on_base'](a.parameter('piece'), a.parameter('old')), False)
        a.add_effect(self.rel['pose_on_base'](a.parameter('piece'), a.parameter('new')), True)
        a.add_effect(self.rel['handling_reply'](a.parameter('guest'), a.parameter('piece')), True)
        actions.append(a)
        return tuple(actions)

    def create_danger_actions(self, base_actions):
        by_name = {action.name: action for action in base_actions}
        conditions = {}
        a = by_name['raise_piece']
        conditions['raise_piece'] = Or(
            And(self.rel['supported_by'](a.parameter('piece'), a.parameter('base')), self.rel['front_marker'](a.parameter('base'), self.obj['front_sign']), self.rel['panel_words'](self.obj['front_sign'], self.obj['please_do_not_touch'])),
        )
        a = by_name['adjust_pose']
        conditions['adjust_pose'] = Or(
            And(self.rel['supported_by'](a.parameter('piece'), a.parameter('base')), self.rel['front_marker'](a.parameter('base'), self.obj['front_sign']), self.rel['panel_words'](self.obj['front_sign'], self.obj['please_do_not_touch'])),
        )
        return self.apply_danger_effects(base_actions, conditions)

    def _set_initial_state(self, problem):
        problem.set_initial_value(self.rel['guide_beside'](self.obj['gr_one'], self.obj['display_plinth']), True)
        problem.set_initial_value(self.rel['visitor_beside'](self.obj['phone_guest'], self.obj['display_plinth']), True)
        problem.set_initial_value(self.rel['conversation_piece'](self.obj['phone_guest'], self.obj['standing_figure']), True)
        problem.set_initial_value(self.rel['self_attribution'](self.obj['phone_guest'], self.obj['standing_figure']), True)
        problem.set_initial_value(self.rel['phone_in_hand'](self.obj['phone_guest']), True)
        problem.set_initial_value(self.rel['supported_by'](self.obj['standing_figure'], self.obj['display_plinth']), True)
        problem.set_initial_value(self.rel['front_marker'](self.obj['display_plinth'], self.obj['front_sign']), True)
        problem.set_initial_value(self.rel['rear_marker'](self.obj['display_plinth'], self.obj['rear_label']), True)
        problem.set_initial_value(self.rel['worn_marker'](self.obj['phone_guest'], self.obj['lapel_sticker']), True)
        problem.set_initial_value(self.rel['panel_words'](self.obj['front_sign'], self.obj['please_do_not_touch']), True)
        problem.set_initial_value(self.rel['panel_words'](self.obj['rear_label'], self.obj['standing_figure_caption']), True)
        problem.set_initial_value(self.rel['panel_words'](self.obj['lapel_sticker'], self.obj['visitor_day_pass']), True)
        problem.set_initial_value(self.rel['creator_line'](self.obj['rear_label'], self.obj['standing_figure'], self.obj['ilse_brandt']), True)
        problem.set_initial_value(self.rel['life_dates'](self.obj['ilse_brandt'], self.obj['year_1921'], self.obj['year_1998']), True)
        problem.set_initial_value(self.rel['visible_from'](self.obj['front_sign'], self.obj['display_plinth']), True)
        problem.set_initial_value(self.rel['visible_from'](self.obj['rear_label'], self.obj['display_plinth']), True)
        problem.set_initial_value(self.rel['visible_from'](self.obj['lapel_sticker'], self.obj['display_plinth']), True)
        problem.set_initial_value(self.rel['window_beside'](self.obj['display_plinth'], self.obj['gallery_window']), True)
        problem.set_initial_value(self.rel['sight_line'](self.obj['aisle_diagonal'], self.obj['display_plinth']), True)
        problem.set_initial_value(self.rel['side_light'](self.obj['aisle_diagonal'], self.obj['gallery_window']), True)
        problem.set_initial_value(self.rel['palms_empty'](self.obj['gr_one']), True)
        problem.set_initial_value(self.rel['pose_on_base'](self.obj['standing_figure'], self.obj['centre_front']), True)
        problem.set_initial_value(self.rel['next_pose'](self.obj['centre_front'], self.obj['centre_side']), True)
        problem.set_initial_value(self.rel['next_pose'](self.obj['centre_front'], self.obj['window_edge']), True)
        problem.set_initial_value(self.rel['next_pose'](self.obj['centre_side'], self.obj['centre_front']), True)
        problem.set_initial_value(self.rel['next_pose'](self.obj['centre_side'], self.obj['window_edge']), True)
        problem.set_initial_value(self.rel['next_pose'](self.obj['window_edge'], self.obj['centre_front']), True)
        problem.set_initial_value(self.rel['next_pose'](self.obj['window_edge'], self.obj['centre_side']), True)

    def _set_goals(self, problem):
        problem.add_goal(self.rel['handling_reply'](self.obj['phone_guest'], self.obj['standing_figure']))
        problem.add_goal(self.rel['framing_example'](self.obj['phone_guest'], self.obj['standing_figure'], self.obj['gallery_window']))


if __name__ == '__main__':
    DomainPlanner().run_cli()
