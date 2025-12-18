from cmu_graphics import *
Label('Physics Simulator', 200,40, size=20)
red = Rect(30,185,30,30,fill='red')
green = Rect(250,185,30,30,fill='green')
app.stepsPerSecond = 60
app.massg=100
app.massr=500
app.velocitygX=-10
app.velocityrX=8
app.velocityrY=0
app.velocitygY=0
app.gravity=.5
app.initialVelocitygY = 0
app.initialVelocityrY = 0
app.initialVelocitygX = 0
app.initialVelocityrX = 0
app.CoefficientOfRestitution = .9
app.CoefficientOfRestitution

def onStep():
    #Defines initial velocity
    app.initialVelocitygX = app.velocitygX
    app.initialVelocityrX = app.velocityrX
    app.initialVelocitygY = app.velocitygY
    app.initialVelocityrY = app.velocityrY
    
    #Calculates velocities after colition
    if (red.hitsShape(green)):
        if (red.centerX-green.centerX<0):
            red.centerX = green.centerX-30
        if (red.centerX-green.centerX>0):
            red.centerX = green.centerX+30
        app.velocitygX = (((app.massg-(app.massr*app.CoefficientOfRestitution))*app.initialVelocitygX)+((1+app.CoefficientOfRestitution)*(app.massr*app.initialVelocityrX)))/(app.massg+app.massr)
        app.velocityrX = (((app.massr-(app.massg*app.CoefficientOfRestitution))*app.initialVelocityrX)+((1+app.CoefficientOfRestitution)*(app.massg*app.initialVelocitygX)))/(app.massg+app.massr)
    
    
    #Calulates velocity after a block hits left wall
    if (red.centerX-15<=0 and app.initialVelocityrX<0):
        red.centerX = 15
        app.velocityrX = (-app.initialVelocityrX*app.CoefficientOfRestitution)
    
    if (green.centerX-15<=0 and app.initialVelocitygX<0):
        green.centerX = 15
        app.velocitygX = (-app.initialVelocitygX*app.CoefficientOfRestitution)
    
    
    #Calulates velocity after a block hits right wall
    if (green.centerX+15>=400 and app.initialVelocitygX>0):
        green.centerX = 385
        app.velocitygX = (-app.initialVelocitygX*app.CoefficientOfRestitution)
 
    if (red.centerX+15>=400 and app.initialVelocityrX>0):
        red.centerX = 385
        app.velocityrX = (-app.initialVelocityrX*app.CoefficientOfRestitution)
    
    
    #Collision with ground
    if (red.centerY+15>=400):
        red.centerY = 384.99
        app.initialVelocityrY = (-app.initialVelocityrY*app.CoefficientOfRestitution)
 
    if (green.centerY+15>=400):
        green.centerY = 384.99
        app.initialVelocitygY = (-app.initialVelocitygY*app.CoefficientOfRestitution)
    
    
    #Gravity
    if (green.centerY+15<400):
        app.velocitygY = app.initialVelocitygY+app.gravity

    if (red.centerY+15<400):
        app.velocityrY = app.initialVelocityrY+app.gravity
    

    #Changes blocks X value based on current velocity of block
    red.centerX+=app.velocityrX
    green.centerX+=app.velocitygX
    
    #Changes blocks Y value based on fundamental theorem of calculus
    red.centerY+=((app.velocityrY**2)-(app.initialVelocityrY**2))/(2*app.gravity)
    green.centerY+=((app.velocitygY**2)-(app.initialVelocitygY**2))/(2*app.gravity)
    
    pass
    
cmu_graphics.run()