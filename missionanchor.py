def run(robot):
    #robot.move_robot(200,200,150)
    robot.reset_heading()
    robot.gyro_straight(400, speed=300)
    robot.run_left_attachment(-30,300, False)
    robot.gyro_turn_right(40)
    


