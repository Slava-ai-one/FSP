from controller import Robot, DistanceSensor, Motor, GPS, Accelerometer, Gyro
global return_left, return_right

# time in [ms] of a simulation step
TIME_STEP = 64

MAX_SPEED = 6.28
return_left = False
return_right = False
# create the Robot instance.
robot = Robot()

# initialize devices
ps = []
psNames = [
    'ps0', 'ps1', 'ps2', 'ps3',
    'ps4', 'ps5', 'ps6', 'ps7'
]

c = 0
time = robot.getTime()
# Получить количество устройств
n_devices = robot.getNumberOfDevices()
print(f"Всего устройств: {n_devices}")

# Перебрать все устройства
for i in range(n_devices):
    device = robot.getDeviceByIndex(i)
    name = device.getName()
    device_type = device.getNodeType()
    print(f"#{i}: {name} — тип: {device_type}")

for i in range(8):
    ps.append(robot.getDevice(psNames[i]))
    ps[i].enable(TIME_STEP)

leftMotor = robot.getDevice('left wheel motor')
rightMotor = robot.getDevice('right wheel motor')
leftMotor.setPosition(float('inf'))
rightMotor.setPosition(float('inf'))
leftMotor.setVelocity(0.0)
rightMotor.setVelocity(0.0)
stopper_to_distance_sensor = [0.0, -1000.0]
count_turner = 0

class CommandCenter():
    def __init__(self, time):
        self.MAX_SPEED = 6.28
        
        self.rightSpeed = 0.5 * self.MAX_SPEED
        self.leftSpeed = 0.5 * self.MAX_SPEED

        self.time_past = time
        self.f_turn_right = False
        self.f_turn_left = False
        self.f_back_from_right = False
        self.f_back_from_left = False
        self.f_forward = False
        self.maneur_started_left = False
        self.maneur_started_right = False
        self.maneur_started_front = False
        self.right_obstacle = False 
        self.left_obstacle  = False
        self.front_left_obstacle = False
        self.front_right_obstacle = False
        self.front_front_right_obstacle = False
        self.front_front_left_obstacle = False
        self.f_forward_while_right = False
        self.f_forward_while_left = False
        self.f_turn_been_left = False
        self.f_turn_been_right = False
        self.f_1 = False
        self.f_2 = False
        self.f_3 = False
        self.f_4 = False
        self.f_5 = False
        self.f_6 = False
        self.stop = False
        self.invertion = False
        self.time = time
        self.dodep_time = 0.0
    
    def update_time_now(self, time):
        self.time = time
    
    def update_time_past(self, time_past):
        self.time_past = time_past

    def update_distance(self, args):
        self.right_obstacle = args[2] > 80.0 
        self.left_obstacle  = args[5] > 80.0 
        self.front_left_obstacle = args[6] > 80.0
        self.front_right_obstacle = args[1] > 80.0
        self.front_front_right_obstacle = args[0] > 80.0
        self.front_front_left_obstacle = args[7] > 80.0
    
    def updator(self):
        self.forward_while_left()
        self.forward_while_right()
        print(self.time, self.dodep_time, self.f_turn_been_left)
        if round(self.time - self.dodep_time, 1) == 0.8 and self.dodep_time != 0:
            self.leftSpeed  = 0.0 * self.MAX_SPEED
            self.rightSpeed = 0.0 * self.MAX_SPEED
            self.dodep_time = 0.0
            print(self.f_turn_been_left, self.stop)
            if self.f_turn_been_left:
                self.time_past = self.time
                self.turn_right(True)
                print('1124123')
                """if self.stop:
                    self.f_turn_been_left = False
                    self.leftSpeed  = 0.5 * self.MAX_SPEED
                    self.rightSpeed = 0.5 * self.MAX_SPEED
                    self.stop = False"""
            if self.f_turn_been_right:
                self.time_past = self.time
                self.turn_left(True)
                print('1124123')
                """if self.stop:
                    self.f_turn_been_right = False
                    self.leftSpeed  = 0.5 * self.MAX_SPEED
                    self.rightSpeed = 0.5 * self.MAX_SPEED
                    self.stop = False"""
   
    def forward_while_right(self):
        if self.f_forward_while_right:
            print(1, self.front_front_right_obstacle, self.front_right_obstacle, self.right_obstacle)
            self.leftSpeed  = 0.5 * self.MAX_SPEED
            self.rightSpeed = 0.5 * self.MAX_SPEED
            print(2)
            if not self.right_obstacle:
                print(3)
                self.f_forward_while_right = False
                self.dodep_time = self.time 
                self.f_turn_been_left = True
                print(4, self.f_turn_been_left)
    
    def forward_while_left(self):
        if self.f_forward_while_left:
            self.leftSpeed  = 0.5 * self.MAX_SPEED
            self.rightSpeed = 0.5 * self.MAX_SPEED
            if not self.left_obstacle:
                self.f_forward_while_left = False
                self.dodep_time = self.time
                self.f_turn_been_right = True
    
    def turn_left(self, keep_going=False):
        self.maneur_started_left = True
        self.leftSpeed  = -0.25 * self.MAX_SPEED
        self.rightSpeed = 0.25 * self.MAX_SPEED
        print(self.time_past)
        self.time = robot.getTime()
        print(self.time)
        print('Поворот налево начат')
        if round(self.time - self.time_past, 1) == 1.4:
            self.f_turn_left = False
            self.maneur_started_left = False
            print('Поворот налево окончен')
            self.f_back_from_left = True
            if self.right_obstacle:
                self.f_forward_while_right = True
            self.leftSpeed  = 0.0 * self.MAX_SPEED
            self.rightSpeed = 0.0 * self.MAX_SPEED
            print(f"left_man:{self.maneur_started_left} \n left_turn_been:{self.f_turn_been_left} \n right_man:{self.maneur_started_right} \n right_turn_been:{self.f_turn_been_right}")
            #self.stop = True
            if keep_going:
                print('keep going')
                self.stop = True
                self.leftSpeed  = 0.5 * self.MAX_SPEED
                self.rightSpeed = 0.5 * self.MAX_SPEED
                self.maneur_started_left = False
                self.f_turn_been_right = False
                print(f"left_man:{self.maneur_started_left} \n left_turn_been:{self.f_turn_been_left} \n right_man:{self.maneur_started_right} \n right_turn_been:{self.f_turn_been_right}")

    
    def turn_right(self, keep_going=False):
        self.maneur_started_right = True
        self.leftSpeed  = 0.25 * self.MAX_SPEED
        self.rightSpeed = -0.25 * self.MAX_SPEED
        print(self.time_past)
        self.time = robot.getTime()
        print(self.time)
        print('Поворот направо начат')
        if round(self.time - self.time_past, 1) == 1.4:
            self.f_turn_right = False
            self.maneur_started_right = False
            print('Поворот направо окончен')
            self.f_back_from_right = True
            if self.left_obstacle:
                self.f_forward_while_left = True
            self.leftSpeed  = 0.0 * self.MAX_SPEED
            self.rightSpeed = 0.0 * self.MAX_SPEED
            print(f"left_man:{self.maneur_started_left} \n left_turn_been:{self.f_turn_been_left} \n right_man:{self.maneur_started_right} \n right_turn_been:{self.f_turn_been_right}")
            #self.stop = True
            if keep_going:
                print('keep going')
                self.stop = True
                self.leftSpeed  = 0.5 * self.MAX_SPEED
                self.rightSpeed = 0.5 * self.MAX_SPEED
                self.maneur_started_right = False
                self.f_turn_been_left = False
                print(f"left_man:{self.maneur_started_left} \n left_turn_been:{self.f_turn_been_left} \n right_man:{self.maneur_started_right} \n right_turn_been:{self.f_turn_been_right}")

        
    
    def forward(self):
        print('Прямо')
        self.maneur_started_front = True
        self.leftSpeed  = 0.5 * self.MAX_SPEED
        self.rightSpeed = 0.5 * self.MAX_SPEED
        self.time = robot.getTime()
        if round(self.time - self.time_past, 1) == 10:
            self.f_forward = False
            self.maneur_started_front = False
            print('Не прямо')
            self.leftSpeed  = 0.0 * self.MAX_SPEED
            self.rightSpeed = 0.0 * self.MAX_SPEED

    def get_speed_command_right(self):
        return self.rightSpeed
    
    def get_speed_command_left(self):
        return self.leftSpeed
    
    def set_speed(self, args):
        self.leftSpeed = args[0]
        self.rightSpeed = args[1]
        

cmd = CommandCenter(time)
# feedback loop: step simulation until receiving an exit event
while robot.step(TIME_STEP) != -1:
    time = robot.getTime()
    psValues = []
    for i in range(8):
        if i == 0:
            psValues.append(ps[i].getValue() + stopper_to_distance_sensor[count_turner])
        else:
            psValues.append(ps[i].getValue())
    cmd.update_time_now(time)
    cmd.update_distance(psValues)
    # Вывод значений датчиков
    #print(f"PS: {psValues}")
    
    """right_obstacle = psValues[2] > 80.0 
    left_obstacle  = psValues[5] > 80.0 
    front_left_obstacle = psValues[6] > 80.0
    front_right_obstacle = psValues[1] > 80.0
    front_front_right_obstacle = psValues[0] > 80.0
    front_front_left_obstacle = psValues[7] > 80.0"""
    
    # Вывод состояния
    #if left_obstacle:
    #    print("Препятствие слева!")
    #elif right_obstacle:
    #    print("Препятствие справа!")
    #else:
    #    print("Путь свободен")
    
    
    leftSpeed  = 0.5 * MAX_SPEED
    rightSpeed = 0.5 * MAX_SPEED
    # initialize motor speeds at 50% of MAX_SPEED.
    
    if cmd.front_front_right_obstacle and not cmd.f_turn_left and not (cmd.maneur_started_front or cmd.maneur_started_left or cmd.maneur_started_right):
        leftSpeed  = 0.0 * MAX_SPEED
        rightSpeed = 0.0 * MAX_SPEED
        count_turner = (count_turner + 1) % 2

        print('Увидел справа спереди', [cmd.front_front_right_obstacle,
                                        cmd.f_turn_left,
                                        cmd.maneur_started_front,
                                        cmd.maneur_started_left,
                                        cmd.maneur_started_right])
        
        cmd.update_time_past(time)
        #time_past = time
        print(time)
        cmd.turn_right()
    if cmd.front_front_left_obstacle and not cmd.f_turn_right and not (cmd.maneur_started_front or cmd.maneur_started_left or cmd.maneur_started_right):
        leftSpeed  = 0.0 * MAX_SPEED
        rightSpeed = 0.0 * MAX_SPEED
        count_turner = (count_turner + 1) % 2
        print('Увидел слева спереди', [cmd.front_front_left_obstacle,
                                        cmd.f_turn_right,
                                        cmd.maneur_started_front,
                                        cmd.maneur_started_left,
                                        cmd.maneur_started_right])
        cmd.turn_left()
        f_forward = False
        cmd.update_time_past(time)
        #time_past = time
        print(time)
    
    cmd.updator()
    if cmd.maneur_started_left:
        if cmd.f_turn_been_right:
            print('true', cmd.f_turn_been_left, cmd.f_turn_been_right, cmd.maneur_started_left)
            cmd.turn_left(True)
        elif not cmd.f_turn_been_right:
            print('not true', cmd.f_turn_been_left, cmd.f_turn_been_right, cmd.maneur_started_left)
            cmd.turn_left()
    if cmd.maneur_started_right:
        if cmd.f_turn_been_left:
            print('true', cmd.f_turn_been_left, cmd.f_turn_been_right, cmd.maneur_started_right)
            cmd.turn_right(True)
        elif not cmd.f_turn_been_left:
            print('not true', cmd.f_turn_been_left, cmd.f_turn_been_right, cmd.maneur_started_right)
            cmd.turn_right()
    if cmd.maneur_started_front:
        cmd.forward()
    """if not (front_right_obstacle and front_front_right_obstacle ) and right_obstacle:
         f_forward = True
         time_past = time
         print(time_past)"""
    
    
    """if f_forward:
        maneur_started = True
        leftSpeed  = 0.5 * MAX_SPEED
        rightSpeed = 0.5 * MAX_SPEED
        time = robot.getTime()
        print('Прямо')
        if round(time - time_past, 1) == 10:
            f_forward = False
            maneur_started = False
            print('Не прямо')
        
    if f_turn_right:
        print('1')
        maneur_started = True
        print('2')
        leftSpeed  = 0.5 * MAX_SPEED
        print('3')
        rightSpeed = -0.5 * MAX_SPEED
        print('4')
        print(time_past)
        time = robot.getTime()
        print(time)
        print('5')
        print('Поворот направо начат')
        if round(time - time_past, 1) == 0.8:
            print('6')
            f_turn_right = False
            print('7')
            maneur_started = False
            f_forward = True
            print('Поворот направо окончен')
    
    if f_turn_left:
        print('1')
        maneur_started = True
        print('2')
        leftSpeed  = 0.5 * MAX_SPEED
        print('3')
        rightSpeed = -0.5 * MAX_SPEED
        print('4')
        print(time_past)
        time = robot.getTime()
        print(time)
        print('5')
        print('Поворот налево начат')
        if round(time - time_past, 1) == 0.8:
            print('6')
            f_turn_left = False
            print('7')
            maneur_started = False
            f_forward = True
            print('Поворот налево окончен')"""
    
    
    

    """if f:
        leftSpeed  = 0.5 * MAX_SPEED
        rightSpeed = -0.5 * MAX_SPEED
        time_past = time
        time = robot.getTime()
        print(time_past, time, time - time_past)
        if round(time, 1) == 0.8:
            f = False"""
   
    # modify speeds according to obstacles
    #if left_obstacle:
    #    # turn right
    #    leftSpeed  = 0.5 * MAX_SPEED
    #    rightSpeed = -0.5 * MAX_SPEED
    #elif right_obstacle:
    #    # turn left
    #    leftSpeed  = -0.5 * MAX_SPEED
    #    rightSpeed = 0.5 * MAX_SPEED
    # write actuators inputs
    leftMotor.setVelocity(cmd.get_speed_command_left())
    rightMotor.setVelocity(cmd.get_speed_command_right())