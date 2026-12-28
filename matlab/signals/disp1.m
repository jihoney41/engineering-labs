t=0:0.00001:2;
y0=10*sin(10*t);
y1=10*sin(10*t)+2*sin(20*t);
plot(t,y0,'b:',t,y1,'r')
xlabel('Time(s)')
ylabel('Displacement(mm)')
grid
