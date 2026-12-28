x = linspace(-1,1,5); y = 1./(1+25*x.^2);
xx = linspace(-1,1);
p = polyfit(x,y,4); y4 = polyval(p,xx);
yr = 1./(1+25*xx.^2);
hold on
plot(x,y,'o',xx,y4,xx,yr,'--')  % 4차 회귀분석 결과 그래프
x = linspace(-1,1,11); y = 1./(1+25*x.^2);
p = polyfit(x,y,10); y10 = polyval(p,xx);
plot(x,y,'o',xx,y10,xx,yr,'-.') % 10차 보간다항식 결과 그래프
