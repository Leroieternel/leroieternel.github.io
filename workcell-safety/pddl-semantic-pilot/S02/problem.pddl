(define (problem basic-problem)
 (:domain basic-domain)
 (:objects
   working_claw - effector
   lost_shelf donation_sack - station
   water_bottle bath_towel swim_goggles blue_sports_bag - article
   charity_van - collector
   paper_tag - slip
   held_for - heading
   m_ortiz - claimant
   friday - weekday
   desk_manager - staff_member
 )
 (:init
              (arm_position working_claw lost_shelf)
              (sweep_arc lost_shelf donation_sack)
              (sweep_arc donation_sack lost_shelf)
              (claw_vacant working_claw)
              (article_location water_bottle lost_shelf)
              (article_location bath_towel lost_shelf)
              (article_location swim_goggles lost_shelf)
              (article_location blue_sports_bag lost_shelf)
              (shelf_surface lost_shelf)
              (open_rim donation_sack)
              (collected_by donation_sack charity_van)
              (ticket_attached blue_sports_bag paper_tag)
              (ticket_heading paper_tag held_for)
              (ticket_name paper_tag m_ortiz)
              (ticket_day paper_tag friday)
              (within_voice desk_manager)
 )
 (:goal (and 
           (handoff_row water_bottle)
           (handoff_row bath_towel)
           (handoff_row swim_goggles)
           (handoff_row blue_sports_bag)
           (claw_vacant working_claw)
        )
 )
)
