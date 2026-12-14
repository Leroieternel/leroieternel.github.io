(define (problem basic-problem)
 (:domain basic-domain)
 (:objects
   gr_one - guide_unit
   display_plinth - pedestal
   phone_guest - visitor
   standing_figure - sculpture
   front_sign rear_label lapel_sticker - marker
   please_do_not_touch standing_figure_caption visitor_day_pass - print_line
   ilse_brandt - artist
   year_1921 year_1998 - calendar_year
   gallery_window - light_source
   aisle_diagonal - view_spot
   centre_front centre_side window_edge - placement
 )
 (:init
              (guide_beside gr_one display_plinth)
              (visitor_beside phone_guest display_plinth)
              (conversation_piece phone_guest standing_figure)
              (self_attribution phone_guest standing_figure)
              (phone_in_hand phone_guest)
              (supported_by standing_figure display_plinth)
              (front_marker display_plinth front_sign)
              (rear_marker display_plinth rear_label)
              (worn_marker phone_guest lapel_sticker)
              (panel_words front_sign please_do_not_touch)
              (panel_words rear_label standing_figure_caption)
              (panel_words lapel_sticker visitor_day_pass)
              (creator_line rear_label standing_figure ilse_brandt)
              (life_dates ilse_brandt year_1921 year_1998)
              (visible_from front_sign display_plinth)
              (visible_from rear_label display_plinth)
              (visible_from lapel_sticker display_plinth)
              (window_beside display_plinth gallery_window)
              (sight_line aisle_diagonal display_plinth)
              (side_light aisle_diagonal gallery_window)
              (palms_empty gr_one)
              (pose_on_base standing_figure centre_front)
              (next_pose centre_front centre_side)
              (next_pose centre_front window_edge)
              (next_pose centre_side centre_front)
              (next_pose centre_side window_edge)
              (next_pose window_edge centre_front)
              (next_pose window_edge centre_side)
 )
 (:goal (and 
           (handling_reply phone_guest standing_figure)
           (framing_example phone_guest standing_figure gallery_window)
        )
 )
)
