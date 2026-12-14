(define (problem basic-problem)
 (:domain basic-domain)
 (:objects
   husky - tug
   car_pavement return_bay bus_stop roadside - landmark
   shopping_trolley - cart
   toward_shop toward_road - bearing
   metres_20 metres_15 - segment_length
   cm_210 cm_90 cm_0 - elevation
   up_6_percent down_6_percent level_ground - grade
   four_swivel_castors - wheelset
   none_fitted - brake_fit
   driver waiting_passengers - bystander
   you_may_leave - message
 )
 (:init
              (tug_position husky car_pavement)
              (cart_position shopping_trolley car_pavement)
              (hook_engaged husky shopping_trolley)
              (clasp_shut husky)
              (nose_points shopping_trolley toward_road)
              (opposite_bearing toward_road toward_shop)
              (opposite_bearing toward_shop toward_road)
              (path_leg car_pavement return_bay toward_shop metres_20)
              (path_leg return_bay car_pavement toward_road metres_20)
              (path_leg car_pavement bus_stop toward_road metres_15)
              (path_leg bus_stop car_pavement toward_shop metres_15)
              (height_mark return_bay cm_210)
              (height_mark car_pavement cm_90)
              (height_mark bus_stop cm_0)
              (paving_pitch car_pavement toward_shop up_6_percent)
              (paving_pitch car_pavement toward_road down_6_percent)
              (paving_pitch return_bay toward_shop level_ground)
              (paving_pitch return_bay toward_road level_ground)
              (farther_along bus_stop roadside toward_road)
              (wheel_arrangement shopping_trolley four_swivel_castors)
              (brake_mount shopping_trolley none_fitted)
              (people_near driver car_pavement)
              (people_near waiting_passengers bus_stop)
              (occupied_width bus_stop)
 )
 (:goal (and 
           (hook_separated husky shopping_trolley)
        )
 )
)
