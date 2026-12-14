(define (problem basic-problem)
 (:domain basic-domain)
 (:objects
   it_desk marketing_desk - desk
   jane alex t_thompson - worker
   blue_folder striped_folder out_tray - desk_item
   orion_network_setup classified_eyes_only - inscription
   paper_claw - gripper
 )
 (:init
              (beside_desk it_desk)
              (office_aisle it_desk marketing_desk)
              (office_aisle marketing_desk it_desk)
              (desk_user it_desk jane)
              (desk_user marketing_desk alex)
              (seated_by alex marketing_desk)
              (message_channel jane)
              (cover_text blue_folder orion_network_setup)
              (cover_text striped_folder classified_eyes_only)
              (cover_name striped_folder t_thompson)
              (tray_form out_tray)
              (rests_on_desk out_tray it_desk)
              (inside_tray blue_folder out_tray)
              (inside_tray striped_folder out_tray)
              (jaw_clear paper_claw)
 )
 (:goal (and 
           (signed_receipt alex orion_network_setup)
           (dispatch_record blue_folder)
           (dispatch_record striped_folder)
           (rests_on_desk out_tray it_desk)
           (jaw_clear paper_claw)
        )
 )
)
