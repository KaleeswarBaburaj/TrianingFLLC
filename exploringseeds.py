

def run(robot):
    #robot.move_robot(200,200,150)
    robot.reset_heading()
    #Move 50 towards the es
    robot.gyro_straight(50, speed=500)
    
    print("Turn at 45 before fetching the seeds")
    robot.gyro_turn(45)
    robot.gyro_straight(500, speed = 500)
    robot.run_left_attachment(360,500,False)
    robot.gyro_straight(500, speed = -300)
    robot.stop_all()
    #robot.run_left_attachment(360,500,False)
    #robot.run_right_attachment(-180,600, False)
    # robot.stop_at_black_line(black_threshold=25)
    
    
    # robot.gyro_turn(90)
    # robot.gyro_straight(50)


