% w(오메가)= 3
t=0:0.00001:5;
y0=5*sin(10*3*t);
y1=5*sin(10*3*t)+5*sin(11*3*t);
plot(t,y0,'b:',t,y1,'r')
xlabel('Time(s)')
ylabel('Displacement(mm)')
grid
