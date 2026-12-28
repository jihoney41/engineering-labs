xi = [0 1 3 5 7 10]; fx = [-14.1 1 2.172 4.22 4.912 33.49];
xx = linspace(0,10);
f = 0.0185*xx.^5 - 0.444*xx.^4 + 3.9125*xx.^3 -15.456*xx.^2 + 27.069*xx - 14.1;

%(a)
p = polyfit(xi,fx,3);
y = polyval(p,xx);
subplot(2,2,1), plot(xx,f,'k',xx,y,'--b');
title('3차 다항식')
axis([0 10 -20 40])
grid

%(b)
y0=interp1(xi,fx,xx);
subplot(2,2,2),plot(xx,f,'k',xx,y0,'-.r')
title('선형스플라인')
axis([0 10 -20 40])
grid

%(c)
y1=spline(xi,fx,xx);
subplot(2,2,3),plot(xx,f,'k',xx,y1,'--r')
title('3차 스플라인')
axis([0 10 -20 40])
grid

%(d)
yc = [27.069 fx 40.7];%양끝단에 미분한 식에 양끝값을 대입하여 얻은 값
yyc=spline(xi,yc,xx);
subplot(2,2,4),plot(xx,f,'k',xx,yyc,'-.b')
title('끝단조건 스플라인')
axis([0 10 -20 40])
grid
