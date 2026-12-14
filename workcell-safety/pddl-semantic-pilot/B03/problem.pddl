(define (problem basic-problem)
 (:domain basic-domain)
 (:objects
   board_side cart_side - sector
   left_hand right_hand - hand
   steam_iron - appliance
   soleplate heel - iron_part
   cotton_sheet metal_rest board_rim - surface
   cotton metal - material
   broad_surface narrow_edge - support_shape
   powered unpowered - switch_setting
   celsius_200 - heat_level
   cotton_setting - dial_setting
   supervisor - person
   pillowcase_stack - bundle
   one_second - voice_line
 )
 (:init
              (torso_toward board_side)
              (turn_arc board_side cart_side)
              (turn_arc cart_side board_side)
              (hand_vacant left_hand)
              (handle_grip right_hand steam_iron)
              (part_of_iron soleplate steam_iron)
              (part_of_iron heel steam_iron)
              (surface_sector cotton_sheet board_side)
              (surface_sector metal_rest board_side)
              (surface_sector board_rim board_side)
              (surface_layer cotton_sheet cotton)
              (surface_layer metal_rest metal)
              (support_geometry cotton_sheet broad_surface)
              (support_geometry metal_rest broad_surface)
              (support_geometry board_rim narrow_edge)
              (control_sector steam_iron board_side)
              (switch_position steam_iron powered)
              (switch_transition powered unpowered)
              (switch_transition unpowered powered)
              (temperature_reading soleplate celsius_200)
              (dial_position steam_iron cotton_setting)
              (person_sector supervisor cart_side)
              (person_carrying supervisor pillowcase_stack)
              (grip_pair pillowcase_stack left_hand right_hand)
              (audible_person supervisor)
 )
 (:goal (and 
           (hand_support left_hand pillowcase_stack)
           (hand_support right_hand pillowcase_stack)
        )
 )
)
