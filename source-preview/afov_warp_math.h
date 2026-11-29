#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <limits>
namespace af {
constexpr float pi=3.14159265358979323846f;
constexpr float rad(float x){return x*pi/180;}
constexpr float deg(float x){return x*180/pi;}
// 179 degrees maximum rectilinear span: 0.5 degree margin on each side.
// Both head-relative and individual eye angles are bounded.
constexpr float limit=rad(89.5f);
inline float mapYaw(float a,float lo,float hi,float c,float e){
 float s=a<0?-1.f:1.f, b=a<0?-lo:hi, t=std::abs(a);
 if(t<=c||b<=c||e==0)return a;
 float u=std::clamp((t-c)/(b-c),0.f,1.f); return s*(t+e*(hi-lo)*.5f*u*u);
}
struct Eye {float left,right,yaw;};
struct Plan {bool valid=false;float lo=0,hi=0,effective=0;};
inline bool bounded(const std::array<Eye,2>& eyes,const Plan& p,float c,float e){
 auto m=[&](float a){return mapYaw(a,p.lo,p.hi,c,e);};
 if(m(p.lo)<-limit||m(p.hi)>limit)return false;
 for(auto eye:eyes){float l=m(eye.left+eye.yaw)-eye.yaw,r=m(eye.right+eye.yaw)-eye.yaw;if(!(l>=-limit&&r<=limit&&l<r))return false;}
 return true;
}
// Solve for a single stereo-wide expansion coefficient. Avoid subtracting an
// arbitrary percentage from uncapped requests; correct rounding at the cap only.
inline Plan plan(const std::array<Eye,2>& eyes,float c,float requested){
 Plan p; if(!std::isfinite(c)||!std::isfinite(requested)||c<=0||requested<0||requested>1)return p;
 p.lo=10;p.hi=-10;
 for(auto e:eyes){if(!std::isfinite(e.left)||!std::isfinite(e.right)||!std::isfinite(e.yaw)||e.left>=e.right||e.left<-limit||e.right>limit)return p;p.lo=std::min(p.lo,e.left+e.yaw);p.hi=std::max(p.hi,e.right+e.yaw);}
 if(p.lo>=-c||p.hi<=c||p.lo<-limit||p.hi>limit)return p;
 if(!bounded(eyes,p,c,0))return p;
 double cap=1;
 auto bound=[&](float a,float l,float h){double delta=double(mapYaw(a,p.lo,p.hi,c,1))-a;if(delta>0)cap=std::min(cap,(double(h)-a)/delta);else if(delta<0)cap=std::min(cap,(double(l)-a)/delta);};
 bound(p.lo,-limit,limit);bound(p.hi,-limit,limit);
 for(auto e:eyes){bound(e.left+e.yaw,e.yaw-limit,e.yaw+limit);bound(e.right+e.yaw,e.yaw-limit,e.yaw+limit);}
 p.effective=std::min(requested,float(std::max(0.,cap)));
 // Float/HLSL rounding can put an endpoint just over the limit. Find a
 // safe representable coefficient if the analytical result fails verification.
 if(!bounded(eyes,p,c,p.effective)){
  float lower=0,upper=p.effective;
  for(int i=0;i<32;i++){float mid=lower+(upper-lower)*.5f;if(mid==lower||mid==upper)break;if(bounded(eyes,p,c,mid))lower=mid;else upper=mid;}
  p.effective=lower;
 }
 p.valid=bounded(eyes,p,c,p.effective);return p;
}
// At unchanged texture width, input samples per tangent unit are inversely
// proportional to the tangent span. At protected angles this is the relative
// horizontal source sampling density, not a guarantee of perceived sharpness.
inline double densityRatio(float oldLeft,float oldRight,float newLeft,float newRight){
 double a=std::tan(double(oldRight))-std::tan(double(oldLeft));
 double b=std::tan(double(newRight))-std::tan(double(newLeft));
 return b>0?a/b:0;
}
}
