from gen import *
import re
# 2me のヘッダーがかぶる画像は上を切る
from PIL import Image
def crop(src,dst,box):
    im=Image.open(src);im.crop(box).save(dst)
crop('m_s_michi.png','m_s_michi_c.png',(0,190,1440,1203))
ok=[cover('okita','o_pc_top.png','o_sp_top.png'),
 grid('s2','ホームページの構成','見たい順に<br>6つの区画で',[('o_s_hero.png','代表作の映像','top'),('o_s_works.png','映像の仕事','top'),('o_s_list.png','実績の一覧','top'),('o_s_prof.png','プロフィール','top'),('o_pc_work.png','作品ごとのページ','top'),('o_s_ct.png','お問い合わせ','top')],ch=232),
 tabs('s3','ホームページの構成','実績は、<br>ジャンルで絞り込み',[('o_sptab_CM.png','CM・広告映像','0 12%'),('o_sptab_TV.png','ドラマ・番組','0 12%'),('o_sptab_MV.png','MV','0 12%'),('o_sptab_GRAPHIC.png','広告写真','0 12%')],'ボタンひとつで、見たい仕事だけを表示します。'),
 pcsp('s4','ホームページの構成','パソコンでも、<br>スマホでも','o_pc_top.png','o_sp_works.png','画面に合わせて、並びが<br>自動で切り替わります。'),
 lshot('s5','作りの要点','代表作を、<br>映像で大きく','o_s_hero.png','okita-stylist.pages.dev','代表作8本が、3秒ごとに切り替わります。',hgt=690,sw=True),
 lshot('s6','作りの要点','映像の仕事は、<br>横にスライドで','o_s_works_c.png','okita-stylist.pages.dev／MOVIE WORKS','矢印のボタンでも、指でも動かせます。',hgt=620,nt=850),
 phones('s7','作りの要点','スマホでも<br>見やすく',['o_sp_top.png','o_sp_list.png','o_sp_ct.png'],'画面の下に「メールで相談」を<br>いつも表示しています。'),
 contact('s8','作りの要点','お仕事の相談の<br>入口を2つ','o_sp_ct.png',[('メール','押すとそのまま<br>メールの作成画面へ'),('Instagram','DMで気軽に<br>相談できます')]),
 monitor('okita','o_pc_top.png')]
me=[cover('tume','m_pc_top.png','m_sp_top.png'),
 grid('s2','ホームページの構成','知りたい順に<br>6つの区画で',[('m_s_fv.png','最初の画面','top'),('m_s_roji.png','デザイン帖','0 40%'),('m_s_osh.png','お品書き（料金）','0 45%'),('m_s_mise.png','古民家の店内','top'),('m_s_koe.png','お客様の声','0 40%'),('m_s_michi_c.png','道案内','top')],ch=232),
 tabs1('s3','ホームページの構成','日本語と英語、<br>2つのページ',[('m_pc_top.png','日本語','top'),('m_pc_en.png','English','top')],'海外からのお客様も、迷わず予約へ。',ih=290),
 pcsp('s4','ホームページの構成','パソコンでも、<br>スマホでも','m_pc_top.png','m_sp_top.png','画面に合わせて、並びが<br>自動で切り替わります。'),
 lshot('s5','作りの要点','古民家の空気を、<br>最初の画面で','m_s_fv.png','2me-nail.pages.dev','縦書きの言葉と、本物の店先の写真。',hgt=690,sw=True),
 lshot('s6','作りの要点','料金は、<br>3段階でひと目で','m_s_osh_c.png','2me-nail.pages.dev／お品書き','ワンカラー・シンプルアート・派手アート。',hgt=620,op='0 30%',nt=830),
 phones('s7','作りの要点','スマホでも<br>見やすく',['m_sp_top.png','m_sp_roji.png','m_sp_osh.png'],'右上の「料金・ご予約」は、<br>いつでも押せます。'),
 lshot('s8','作りの要点','路地の奥でも、<br>迷わない道案内','m_s_michi_c.png','2me-nail.pages.dev／道案内','曲がり角の写真3枚で、お店までご案内。',hgt=700),
 monitor('tume','m_pc_top.png')]
open('okita.html','w').write(page('okita',ok));open('2me.html','w').write(page('tume',me))
