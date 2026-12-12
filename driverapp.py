from pybricks.tools import hub_menu
from cls_Main import MissionRobot

robot = MissionRobot()

import exploringseeds
import drones
import Katiedid
import missionanchor

missions = {"1": exploringseeds.run, "2": drones.run, "3" : Katiedid.run, "4" : missionanchor.run} 

while True:
   selected = hub_menu(*missions.keys())
   missions[selected](robot)




