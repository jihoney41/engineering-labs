% A =1, W= 1
t= 0:0.00001:20;
y3=4/pi*(sin(t)+1/3*sin(3*t)+1/5*sin(5*t));
y5=4/pi*(sin(t)+1/3*sin(3*t)+1/5*sin(5*t)+1/7*sin(7*t)+1/9*sin(9*t));
plot(t,y3,'r',t,y5,'b:')
xlabel('Time(s)')
ylabel('Displacement(mm)')
