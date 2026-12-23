import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch
import numpy as np
plt.rcParams['font.family']='DejaVu Sans'
fig,ax=plt.subplots(figsize=(16,10.6),dpi=150); ax.set_xlim(0,16); ax.set_ylim(0,10.6); ax.axis('off')
CX,CY,R=8,5.3,1.9
ax.add_patch(Circle((CX,CY),R,fc='#DFF1F3',ec='#1B7F8C',lw=3))
ax.text(CX,CY+0.15,'0',ha='center',va='center',fontsize=22,fontweight='bold',color='#14606B')
ax.text(CX,CY-0.55,'HỆ THỐNG\nTHƯ VIỆN SÁNG TẠO',ha='center',va='center',fontsize=15,fontweight='bold',color='#14434B',linespacing=1.3)
ents={ 'rd':(2.0,8.5,'BẠN ĐỌC','(khách)',False),
       'tt':(2.0,2.1,'THỦ THƯ /\nQUẢN TRỊ VIÊN','(ngoctrung, thanhphong)',False),
       'ks':(14.0,9.0,'KHO SÁCH CÔNG CỘNG','(Project Gutenberg,\nKhu đọc mở)',False),
       'gh':(14.0,5.3,'GITHUB PAGES','(lưu trữ, HTTPS)',False),
       'ai':(14.0,1.6,'DỊCH VỤ AI','(tùy chọn, qua proxy)',True)}
W,H=3.4,1.5
def box(k):
    x,y,t,s,opt=ents[k]
    ax.add_patch(FancyBboxPatch((x-W/2,y-H/2),W,H,boxstyle='round,pad=0.02,rounding_size=0.12',fc='#FFF3D6',ec='#E0A030',lw=2.5,ls='--' if opt else '-'))
    ax.text(x,y+0.28,t,ha='center',va='center',fontsize=12.5,fontweight='bold',color='#6B4A00',linespacing=1.15)
    ax.text(x,y-0.42 if '\n' in t else y-0.3,s,ha='center',va='center',fontsize=9.5,color='#6B4A00',linespacing=1.15)
for k in ents: box(k)
def anc(deg):
    r=np.radians(deg); return np.array([CX+R*np.cos(r),CY+R*np.sin(r)])
def flow(k,side,dy,deg,label,t=0.5,out=False,dashed=False,up=0):
    x,y,*_=ents[k]
    e=np.array([x+(W/2 if side=='r' else -W/2),y+dy]); c=anc(deg)
    a_,b_=(c,e) if out else (e,c)
    ax.add_patch(FancyArrowPatch(tuple(a_),tuple(b_),arrowstyle='-|>',mutation_scale=26,lw=2.0,zorder=5,color='#44546A',ls='--' if dashed else '-',shrinkA=0,shrinkB=0))
    m=a_+(b_-a_)*t
    ax.text(m[0],m[1]+up*1.0,label,ha='center',va='center',fontsize=9.6,color='#1F2937',linespacing=1.25,bbox=dict(fc='white',ec='none',pad=1.5),zorder=6)
flow('rd','r',+0.55,116,'từ khóa tra cứu,\nđăng ký thẻ (họ tên,\nCCCD/CMND), câu hỏi',0.5,up=+1)
flow('rd','r',-0.55,158,'kết quả, số thẻ,\nnội dung sách, nợ phạt,\ntrả lời chatbot',0.5,out=True,up=-1)
flow('tt','r',+0.55,202,'đăng nhập, biên mục,\nduyệt thẻ, phiếu mượn – trả,\nthu phạt, thiết lập',0.5,up=+1)
flow('tt','r',-0.55,244,'danh sách thẻ chờ,\nphiếu mượn, nợ phạt,\ndata.json, sao lưu',0.5,out=True,up=-1)
flow('ks','l',+0.4,52,'văn bản sách (.txt), ảnh bìa',0.45)
flow('ks','l',-0.4,30,'yêu cầu tải sách',0.6,out=True)
flow('gh','l',+0.35,9,'mã nguồn, data.json,\nthư mục books/',0.55,out=True)
flow('gh','l',-0.35,-9,'trang web (HTTPS)\ncho mọi trình duyệt',0.55)
flow('ai','l',+0.35,-30,'câu hỏi +\ntóm tắt tính năng',0.5,out=True,dashed=True)
flow('ai','l',-0.35,-52,'câu trả lời',0.5,dashed=True)
ax.text(8,0.45,'Nét đứt: thành phần tùy chọn, chỉ dùng khi điền AI_ENDPOINT. Mũi tên chỉ hướng dữ liệu đi.',ha='center',fontsize=10.5,style='italic',color='#4B5563')
plt.savefig('/tmp/cn/ctx/context.png',bbox_inches='tight',pad_inches=0.15,facecolor='white')
