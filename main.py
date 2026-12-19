import gc

gc.disable()
try:
    import posix as _os
except ImportError:
    import nt as _os

_open = _os.open
_read = _os.read
_write = _os.write
_close = _os.close
_listdir = _os.listdir
_exit = _os._exit
_OB = getattr(_os, "O_BINARY", 0)
_O_RD = _os.O_RDONLY | _OB
_O_WR = _os.O_WRONLY | _os.O_CREAT | _os.O_TRUNC | _OB

_RREF = b"""3
0 7 3
1d 1m s
5t 5e 1g 54
0 z 2s 5l c1 r
2o1 2pu 5g 2dk 2xc 1cw
arl ao2 as ako 9hs 2ow 91c
0 77 lg 16x 2kx 5cw apt lmp 63
4t1d 4tfm 16s 4qo8 4v0w aow 47r4 57r4 2eps
j8xt j85e 2dg j7d4 iyog lcw iurk guww 4t8g g1z4
0 1kz 4qs 9hl kk1 16ow 2ddt 4sch 9m9s j8jl 12io1 1cr
8k5c1 8k8hu 9hg 8jmdk 8kl5c 2dcw 8feps 8nedc j8cg 7hpfk 99w5c 4a48w
0 3
t 1a
0 0 2l n 19
yp 242 15g hk
0 70i v9 1rc 3ip j9
1kn5 3qv6 1hc4 6o8 1x00 3274
0 0 cxx pzc 1fyp 2vxe 64sh 3g7 8gl
2otmp 6nqbm 2q804 2uiw 2j4ls 6ck68 3cke8 1ceww
0 ldczm 5ngl bbbc mmmp k43s0 2o5z5 5cccg aooox 3qz9
4r0j5t bu6ole 4qdzpg 193pk 4tias0 bp75eo 4gd64g lar28 5xekn4 9hemf4
0 0 2i139 503rc a07ip k0f1e 16iv5t 2d1rwg 4q3jsx 9g73lu iyw8ap o0af 1ny39
8f905c1 l1nva4i 8fiznk4 jzsw8 8e50jkg kzfzl0g 8jyr1vk 9fwn7k 7wd6vb4 jzxwf7k aiyxeyo 47mi48w
d
0 0 t 1a
1ex 2v6 2gc
199t 10fm 15gk o94
0 0 0 rse 27cl 5ss 8kq e41
8sf41 6y8qq 8fkg4 4aklk 22lxs 148ww
1uus5d 3w8fsy 3s44ck zdnk8 3690nk 8u8f4 306474
0 0 gghnus g6maru fmok5t 1ybcww es4l6p aobc02 36zbl 5f1qi
lx73y0x 7cuolc2 r08rnyc rn4kzd4 d87erkg fkxr8g dj8at6o td6l9q8 ohkxatc
39jzn8xt 5uw4tgci c0lk3rwk 9qzcw360 ca4h534g 3gh7ggw cgjmd45c a0ts9gn4 bpaio45c 6j3yo1z4
0 0 0 3y9q0we bugohsl rn4kzds 1jabnzut 36in20zq 6gz7cbno d1wlwagy q3taam0x x1g93b 195b2iy 24piw5t
n73zprsw1 15m9e03qbm 2di08854w4 1x9kimt8ug 2fmkqo2mts 6528kjkw 2fb67ipdts 1ws0yn4xa8 2ci2i54bnk 16rfwah5vk kt4p51n28 bljzuvy0w
r
cx ki
fa1 94q 4ms
0 0 0 0 3tq 7t7 ffh rs7
agwch 5jiw2 2s49w 1e25k op8w
622on5 938936 1g0ukk bafxl4 agwpc bu8s9s
a2r6e4h 19cbpxe 7zh3ldw 5a6cqa0 4jm58w 51c1fa8 8m4b3cw
13vozta9 1w07icjm 3m00m2h0 721eifbc 1zv9xqo 761eywio 3s051su8 27rdy8ao
0 0 0 0 vr6bdow 1rkk89ig 4enez6mc 8td26agy hmq4i8e9 2h9arbb 47z36nh 82janqj fw5b6jy
v9fejo1dt 1h6ptn8veq 2toh637rwk 5kmggael1k e2l9sro0 5juas0s080 2si8et6c74 1eu8tx3af4 qlcwtxo1s fmpp9u134
69hd7wxvk01 rr288u9o1u 4ydgw8brtac 39xmbd5l5hk 68tl4j6kw 3aa36vq2v4w 4xi907623i8 thelttvybk 660hvxo5n9c 6xrk27kfeo 6hsgyut258g
2wucgdcg0m4h 4ehvj56er3eq ongwshvek1w 5kdgl6rxfk08 2ruikd1rtc 5k7x2arnrgo0 p1c3lwf5w00 4dq54mahn7uo 2vx3lk5lzif4 32xm3k8fbwg 2qongsydwkcg 4qtl78oyf4sg
0 r
0 1fr mr
0 0 0 4ms 94q fa1
8xxq9 7730i 86tqc 4sgso
0 0 18hwxz 42mqve 1qp2j5 9601a diqb9
1ifvdoh 3j7a876 72ovog4 e53zwlk rs1jexc nqs8bts
0 0 0 0 2nubge1g 33r3s7xe 1buyf77l 10huu96 2iong75 4b2gejm 840pp1w
0 6bkrf99tv lydnq7mro 1cm2bflqmh krgkh46j5 az6u039k0 16bbhmvy9 4bnwyajcx c0407n4r
0 9diuq3hr0i khsoqk5s79 115tgl8tngo 2309g8c1jpt 2ein1pdviu8 11ihihgda9 27kkgfybg5c 2ao87j7ffup 8bm5jvgb9
7s0vp1rsor9d 69kni9teaewy 7cjmo0wuv5l0 3wbjtngnyjuw gncpu8ky0pc 3p6tcpjfz19c 7sc0cryk5v0g 7hgedxkkkp6o 212vq9cuimm8 6346wn39xce8
0 0 0 0 tuqkafq7s3ks tkvzdgs8axii tkyesv27k8x tb29olni8fwo qapcwo0snn61 7e7wq5b3pyiq oxnwfh8vqxos 152w0jkxkfs 1joda2qjxuc 2mqmig251r6 50z4s89j1vl
ol0o0h8az6ups1 jsjv3dzop325mq n8agmmt285d538 cazvbd612hfnyg 1hauhut3k03f9s bq9yeahwi3sk68 ol9f1imgiwe3b4 nokt0swipq6y68 65hxp2gas2fj7k jrbzy4lloiokxs 1lonkbjwgromps ingmpku617l88w
31
5r1 94e
r5tt g8ea 88hw
1crkk1 2yv0zm 1m80tw ooptk
jim5dt 13jxa76 273tlyc 4dndci0 89so33k
4kf4mddt 7emsk5c2 fpsmtu10 ukqeeoso 3pbj8cls zok4tg4g
pmrd372wx 1rofbcc802 3o02p3bp50 1us7fljb48 xe3oobimo fx7ti07fk 6eovdwj40
0 0 0 0 0 0 2sy94a7fwx 5mafe5cive 1kw6usyqr 3xsoqaxmf 6prrljfat cn5iki953 pog4cxl20 1eyy2g78rf
8thww6e2st1d m0i3bw302v42 1a2turtzh8etg n3vpac499gqw bjy0wbhdjtao 5rz0g5msmza8 2vzbyph6s0n4 1dj5hb00pz7k judb2cn6o74
kqdbkysnb6a69 v918oijwsrl6q 1vmgjz3pqahi4k 3okmec4rf5ww7c gufayvm8xogsw 4dubqkjsrpihwg 45ewxsxnfc2tc 4k5r2md1ph4sxs z5nwa0g4y41s 4lm7p735r6almo
z30hyu0ebspq0x 1nskqehf06jxfk2 32xappetjisa2o4 6a6ijer9nw8wb2g cims6op1rd32428 dv5u7p4se4cmcg d3fivktxurw0abk 7q2jh5cunwv5hts 1qe89yn1knb8xs 7so4t9acggkn94w d9x0uv5e3igxwqo
mbikoa3b8zr69gxt 1jfbux3qsy38umxaa sqy020iw6j0531ms ay29ons05jcqakg8 1e0zk74wjzve6vps eemkf165ig3lct9c norfa3meomcxs6dc 18g40uynlhw20p5kw 32tvz27iolibtog 18nstuhk9dqupij28 nd8bkizhb7wpfv28 dq0sh0qm4j6mcfls
63
0 0 5r1 94e
4gzld 924vu 7r7ks
1m8jffl 1i12jzm enq40k 1f6dfnc
0 0 0 0 hcjosad 13jxa76 2od4exx 4dndci0 8t5qrn5
kp9392p4x 18p1it90w2 2kdce7q9vo 2dt6sz98nc mcy6sdnv4 1xflth4ilc
gt1khxtw8x 138rzu3bybm 26j5fy90s90 4d2avlcuky0 8q31um1sbdc hak774lf3ts esuqjnrcq80
0 0 uu7ttnpii0w4 xl5cu5h4liq2 t5xhuif02hap ff3x3tx4kk68 1nfr1woxixj5 eumkg42iqwea 6av7rz2yr0x aouga4vii6i
2vfgvtgd97oykh 62ni5v2ccrrbwi cujs4gw55xhfyc pr2ircakv8ngnc nydgdhtk7mxi4w 6g976z91jlphk0 jtf6hbkysl5tmo 1invjjvxxsdk00 imu3xy12nl3xfk
174kpkv8640ms1dt 2b5dnzt9het0a1vm 4kkthnyhy0op4k5g 3nmi1wbjtl4gkt1k 4k72c0t7iij79c0g 2a6zom5o9k2kaja8 1501mmm4hdmf4uv4 klgs9qw7ymyd7cw ae68lc38r6zptkw 5e2l75ac35eedj4
0 0 0 0 0 0 0 on6lmasoxiu9xpp 21vdxbao9ubjvxa9 4sdiutnlyy7zjaci 9krhb2ggnsivss2c c4ca3hrzfifod7 i6ugnkvlarnyqo s5x3kmzgsv515c 1mxft3mio8g56ko 36tolek856usorj 66ps9ovl03dnpj6 cgglysspt6br3ve
1oig1quje7y76tza22p 38ozf2713e8sjd0v56q 6f5vxyr5l534wpzmvic 54r7apezyfzme3p7ymg 6emh3fdrrdrye1wdo9c 37cgat85bgpj8kdcb34 1lo85sgbmov4cflw1fk su42ie3f0ilas5zslc edub48ofp4lfd0ynsw 784ujkmomf0whq3vuo 3na3vb0eqg5tnduiv4 1w2r1ypmn3059gj2m8
0 63
2k0h 41ya
0 0 en3ud 3lv6f 71c19
2dzafqp 4vjrm9e 9ms26lg hcf0eyw
0 v92qq3uq 24519l0qt 3gk8rnk08 1qi4q8h4h 9huha8j9
0 0 0 0 0 0 1mtpvlv7x 3ai0hlaqk 6l0i6uerf d60irthh3 qb583rkum 1f2l6kiy0c
0 0 bq4y5a49ql8l 14i67vloai2w 901idguumm8h 4i0rywhdwiaq 9k7inhrgtakh 5dm764zhdh3 d6u70rtmb4l
26oqo1azu1dm9t 3q6ih5f2isn1fm 74i1uockmexa84 dx8m9u4uans1s8 3xswk8lwrwhsg e54rmkh2cqdm3k 7gcha64zwe0hfk 4ddh9bey60664g
0 3lu1ttz8ygqjfdoi 1qm9t2sctdx8iwat 2yu284d483l5ohl4 1toojmejge57e0pd 3h8jloe2ahoubc4g g88hu7xt59vrj29 wgiy0zzvru06t1c 1sx1w217ib2vnh1d ih273nnw45fqz9
1dcgjot2v2xj7k8935 2ca6k4jnsfak6xl72a rethqcjg580s6tqc 2b2hyc0ng33hmle1hk 1f5yo1pglftdwaa3v4 6e8uvcblvgh3bfl7k 15lz9izcbhflbzz0hs 2pbjunalcxw4x0qao0 1fbg3v7fd8cd4cf668 l16jlp3kyn0gq4p34
0 0 hb8ypubl4gg73i4b9h 179ijca4jpk1j74xmh4 2iujd90x9hsqvwienf5 53utvs254pzgdv4x89u 9risrfi5q27fc34f22p 4t225d4hwzdwk5dhwn4 2jxelknklra59hyukg1 ymhxfon68wwe6u0742 mpmhzrtv0nxzl73dvl aduvmbnibftks1jzr pxi6xp36cj569v239
4hen1lhd0u0089bh1ibl 6u0f1ma7d73ph8zxu7sy eqgchffuo3y4r9t1rmkk t1jrwih60v2qmnqgfxmw 1masa21shvs9nu1cy26mo 38lkmjj37retnyob80i74 6h756nkr1di515qfhv6m8 cy6lvk9cqg7g661ihcy2o 1m33jt0ybsyryulgan7r4 fd7evyv38i8vh53zxqsxs do0u38keqe7exmfivabk fxohk9zcjqsda0iu2i2o0
od
0 a81z 4htf
dsdgyx g3sole 7y7a0c
0 0 0 0 2dzafqp 4vjrm9e 9ms26lg hcf0eyw
0 dpgw10n7n 1352sy5tj8 26nck9iru1 4p0znvl701 aj79jx1cr
1tfd6a0izzep 3x9d98g2tb7m 83xqa9bhg2ys 7j7d297fbytk 1yo1dwcyj7rk 63fzmhohvfa8
rksrx7ntx56v5 1h1zyh87k28pky 2w849nyip640p0 5sewe1ip0zar9k 4omu88mbn0zguo 5u9my4vecsshwg 32angq4312uy0w
0 1dvzzntx6644l8ub 19m3hj65j9i6d2pw xdq3hple3okml1l 17bhd78nsenh4ykx 5evp6jm6q7930v4 14yss16gmm5fkoch 16hu7wrt8p344bk1 nol978ertm0kbf
0 0 0 0 0 0 0 0 b01h6ig0g7i8h1ed 1jqwa24z09e8gq0 3v4hcxtbjs6ahhg 66zle2yswbmxh1m d5tmx8uj5dq6wyd orydkbipawnyjky 1ebr886184tw3xog 2r3rju96ssoy4obu 5i7pxgjvwzwkm51d
qbbnacpmtzo39ljnc3l 1l31t8evbxbjsz9b77cy 2zkq3j88xw7cinxun0g4 2nfnot29314e0ipkr30o 739eymxndyjsicvizo0 2xmews2x0npsufgzpctc 2w25s286whtauiduhe80 uachrr1sg1lq286bnk 2xdmifkfi3k4x0slosu8 2x4yyql3jbwc7h6lnmdc
0 g6s6wpa5qervwut6wp2bn 14gygv4s8ad2qhaa39qb5w 6qs17yv2z5arnzb4yh72h 14r6jhru0l1k1ul08axtzl 1a44e0rvv64xjovet27mo 14zocnsdqo5zu4fpdu2o1t av6me6hp3kaj2h5hmb0ch 174r97o3blawk3250695a8 aq239v8sc0xk084hnymm9 15lur8vd07p9nadr0cj4zl 1gnpxwdor10b3f538s0r
g02ul3wta33343o9l0k34zl xplrkbzwqpug1dtpolophc2 1z8qbws9jjsyl7qaj5oyfytg 1ugmiz77hj21bnjqkeblw4js h17l2rw3cydzgnccti2j30w 1grc2crycrwfy261kytekyzk 8rp4ebcfimkhudbduj7874 1ha827zmbjspa0iktdd9575s hw7xee35h8wt5v420fcrvnk 1trnhfdua1uou95p04agd1q8 1vej928hjesy7ya5hnrbflz4 w05oyjbvr3knouxzjefhts0
1cr
14w7x 1sv8u
q12tzt 1fazfay 2duf4ok
gzey7xtt yockearm 1whzjiwhw 3fcaqyg3s
55wuzqu8ykh 2qf3tem130i 1ddvqi933k4 ooy606lm20 c6n0gwkmsw
19mciu4ydwsjl 21zbo57025rr6 4czklw8d13kqs 8hex2cjl1xedk 10zp7jchr6l00 9wf3reud837xc
448ng4jh3k5duo1 6bj3u7clgrcfc76 dfgwjat78tl5yis 1kw9tl8fcnevmko fpiyn6duo2znmds e826m9agffotuo ga0ifbx83rc78sg
agxq79uvd5eupigox pxa9avv9cnxkjgpaa amdtwy5py8knfvk78 b34tfl8goh0xteko 9urjxlgrvvhcn2vio opso5dsgmlsptq0ps d1dd59saoech1foe8 58h8wz9ka7c9iqglc
8c4uj6imaz5oaqtzbi9 k9hvr83he1hwnspurk2 12ly93fp1yyvvlnho4jo go9p3i90dpfwya7wefc 1xlskq3lycj8pk55tlc jjnyj6ivcdnz2ifsbhc vf2dxv154slkz5uln40 52djoiup49117ks194w 12z07yvm9vr5ophd72tc
dpa9r5qr9u2j8xi5ubr5 y893xq98sotjwaxpolj6 1zvab3mxt41fz7jbbkyro 3zqoy1vycw19yt3n7tqtk 7zhdw995nydytqg4gvpqo fyyrsd1qm31viudmsvhuo vxxf8y7z9022hy9ktm7gg 1rsfvwsbx8dumovcvmklmo ufbz8cb2p4ftu5oyivf9c c6h4nzpitrfv8aijoxfr4
4sxgkyxykg3poyzjckw5kox c05kyruj1srsb48c0i4ei9u p7ghq3eg8or3cttm63ie0hw 1f0hlmzak6oknbmmkifar4zs 2u92ej0gmrs1dziv1askzz0w 1f5vrm1c0d6kv8khw5j8dt0g pkxvt0e9y6gifh4sp01w668 cr4eu4a42f3ls7ir2gzilj4 6av4fj4bycxu69gzlid0we8 301e8oymxlpuvv4mf9p2800 178d58qhn44tjeoh39ywfeo
16nje39945umi2gar2opd85q9 20ixazctuw16b8ofry6so04qq 3ungr1qm1x7hjoy7olmhb2whw 7l1d5pno6vnqrbip74120u2h4 f87ihm85cp2q707ugmrdxvr4g ugf1nhrudx9nbgo439ckbt34w 1owu2mpoxl8k5za1di5a979c1s 3drjfg84yw1oslvzwg21f4743k y4o57pgiuykawzvxuca2n1fk 3f6qfo1o73yst22ocvkgg5vev4 1sgtl38bmcde15u8j0r5pb33ls 11wx8iw0g5gmxreuk86swxo6io
0 1cr
0 0 14w7x 1sv8u
0 0 0 q12tzt 1fazfay 2duf4ok
29sxm0vtu9 23w65nqa4i kl9ymm4vo 1zvwy13jy0
0 0 0 0 atwgf0yc9p7 ysihqd693s 1ddvqi933k4 32li1kdhf5e 5i01h929r3l
1bqnrdnihwy18h 33jor7wsmc608y 67cf1pduh6blz8 ceg9wap1c6zmbs ocyn3kc0qyei4w ktkxjtjvohsov4
0 0 0 0 0 0 0 732lqq5h2nxrx1 e826m9agffotuo sg4wslv3tozyrp 1kw9tl8fcnevmko 35sj3e9jsj9jsup 6bj3u7clgrcfc76 cg60g5qitd9ifdg
0 0 399whixyjt2lfvzax0 7lqp762mdzmagx1dl6 e451bst3b0ut3i9clt tav166ssbwjiiebj1c 1mlvhocoib7akgg2hj5 1u9qxnri72d6puechoi cfmkraypbmpuz0si9 l3byaxw8eo4edbvyi
0 5bqptmtol1yan55c0pjb6 a9kkexbxlp3utuqm2jksl 6jg6yjcoga1d1anarzrpk aeoftbdnm7aa5m065mr69 5no55noomsd8splmcuwww nyu839vqz005s3gb1zr5 1bxoghfy6b53rccckhu2o 2nvcwyvw9ptm5iojiutxd 1508vh1f38palndejgb9
4fcwndnxxxe67641ltlf8xt 80zd18usdx6ml0l3p00xvya g7bspfqfatvxqjbsaaazymc wxioflmf0865t3dwu06qzgo 1tpmt9y6rkkwicesr1mp75e8 1it5n9byxe4xdv7pdij9cysg 1z77t2u6tnwlbop8c1rkck00 83nwcs10ueag96pi6t1rmo0 1s55xj4sjgqphmtnbuhclou8 1txttodfjcvov03fiho2hzwg
0 0 0 0 0 0 y5pxx4hht59iygs8ym7dulbf 3bftqqhmad38m2vwew7y05sp4 1axs23pz7klhtm4w5gqmx82tb tux31pmb9vyubo0dslfo64ua ple34u4lxrsr5nkery4v7j96 3z1xod3ui4tf51fgvmy9ib2 56flzc0ledwk948igoi1pad bs4ynqnkhnelenn3g05n1vq jiixm5uawvrg0sekmeg9vr8 145jgrznm6qddanjhsvqk6oc 26a6w14wtbhg0nk43y5vqvbo
4kbtx78mzj87wvefe8v3zided2ip 9vfqhzzgqk0ogtd27905gpbgei9u ip38izrj6bc8s2gn2fj2881h2s5g gl3fgso3tt91jjfafcpl29eejjm0 14fdx0zypo1vd0i4wwcbkyu5vvv4 i6p1tlpf66ooy63lejpmy3cd77s0 hrqmy99yljvtx0mgtmhefs5dgbpc 28uru1zxf4fbel4u0s240k7zq9a8 jt4eunorfd7d5zrbqzo08w038buo eob3i0png2t962s3ozzxzdb4q328 hvaitvzp9mx6qehrotpik1f9tkw0 9vmgmyh64f2ta5lhor4y4zo715a8
5f1
i6bip stvxe
1a9x1bnl 2j7iz7gi 48m2wbno
dj3wquf3dt tnevv7wsdu g5kl8yebx0 6ul5d1okfs
42w6pkrgevazl 25rhokfmmtqw2 130qupz6g581w jidnut7qrdk8 9mkulcuiwmeo
gseaj3458n5hqwx p6x5eq3zi672uo2 406mov8zser3qro vagmjywv4oeduq0 t0lve9pk8wzmog wtcb2v4os6f0vmo
1g21tbf6n9w2ao53b5 27wfrn690p7h38vxmq 4ps0d3js9taxsnz5z8 jza7q2nuylbndtpmw 5ildhys9s5sgziimfk 4ztghw1w6sx0k1wrk 5psdkxte94ey8wwhfk
7rsdzt9gmwq9bmwasqp fkncy58hb0nn21lwhz6 v5avceahw1djksadszo 1qalqpkdf9gwez7tek94 3gl7hed0bcnacdzhb6kw 6x6etbh6h8cdar4fft40 dubqnzc5l7tr6sfmq1c0 rgzhmha64a32895xubnk
17gcrl74jjpw37vk8x7q6td 30grpof1umm5m87dk3puayq 6b1a4stz4zncbh40r9zx7no 35ush1lxqqufrwmhrffcqvc 1kxf3c5ifi4a2uyje2gxseo sgpjo281a09d2mfe7dtstc e8bwzlkeuwu948i7vaugqo 6s1u5t7qpvvbgp04kebbsw 2prsqcb8gvygqew9mp5on4
aoluy8xgxy0bcz18gsn28e81 h3wsvqp5g32liol9sgdx28ea 10cru4qnbmbitfj56x2cs2upw 20pmd6ipg5qukwddmqpfghds8 41f8qgg2nrsma46g6chnt1csw 82uhgthb2a3a1jmiv6ecbwhls g5ow8hetjhb920dey8ejsalog w993o0t68azwmvzzyprwnn7gg 3svaf1xgw3t0exujcn83f6nsw 11xhm724q9d8dkq7mm0pmuusjk
1fq8n70w064gd72e6b0rbcs6ivwh 3i9nxeb6ugalm2tsfb1fdrhg52iq 6ntcrkwlq0f19j8l6wip4fmkum84 2tylp387jzm1zq6eottmqn4kzj7s f6bw4h2zofxnqtjxwp4csxjy2hc 3jrig787htifzttz71c4ygc9waw0 5qq7wmn07aczn3fgy51zgkw22g5c 6dev30ls8eps6z6realt2k4e2kg 5cocwbk5r9cpz3v4nuulq37c2dj4 2vty1cno3remptl82o2rksob61vk 1opbt0i5etluzoi485eror66phq8
5ithy56gcdohc49jcysxpebs86dxc1 8jrnlc3gnjz0y2xe6tzikw22z98u82 hyb9qdh3ptfo7koesgytp16s5k7f2c 10beklbzocdbf8gbbbllax6xekcg6bs 5jeswo9tcc35kfl7yw4is1rwpvvocw 18tm4w3xro0ysbtb6axlaeep7aoyi3k 5lrxdjh37bmqw4gvavm0jemrdxzpds 10ey8x60lxmp01l69dw4imd44930r5s i5zxcs4rrrd8f18a2c6f7i26j3qm0w 8z5myjyw7yy5dh8gmase4e9afxg6io 49vtso2sookpkdkgjgeps3bfko8bgg 2reqz2l86iz61nfr8t7lsdc997y4u8""".splitlines()
_B36 = (36,) * 20
_CACHE = {}


def _solve_dir(idir, odir):
    rref = _RREF
    b36 = _B36
    bc = int.bit_count
    jempty = b"".join
    cache = _CACHE
    cget = cache.get

    for fn in _listdir(idir):
        if not fn.endswith(".in"):
            continue
        fd = _open(idir + "/" + fn, _O_RD)
        lines = _read(fd, 16384).splitlines()
        _close(fd)

        idx = 1
        ans = []
        app = ans.append
        for _ in range(int(lines[0])):
            hw = lines[idx]
            idx += 1
            info = cget(hw)
            if info is None:
                sp = hw.find(32)
                H = int(hw[:sp])
                val = int(jempty(lines[idx : idx + H]), 2)
                idx += H
                if not val:
                    app("0")
                    continue
                W = int(hw[sp + 1 :])
                vals = tuple(map(int, rref[H * 12 + W - 13].split(), b36))
                if len(vals) > W:
                    nulls = (0,)
                    for nv in vals[W:]:
                        nulls = (*nulls, *map(nv.__xor__, nulls))
                else:
                    nulls = None
                mask = (1 << W) - 1
                cache[hw] = (H, W, mask, vals, nulls)
                piv = vals
            else:
                H, W, mask, piv, nulls = info
                val = int(jempty(lines[idx : idx + H]), 2)
                idx += H
                if not val:
                    app("0")
                    continue
            cur = val & mask
            prev = p = 0
            for _ in range(H - 1):
                val >>= W
                p = (p << W) | cur
                prev, cur = cur, (val & mask) ^ prev ^ cur ^ ((cur << 1) & mask) ^ (cur >> 1)

            acc = (p << W) | cur
            while cur:
                bit = cur.bit_length() - 1
                acc ^= piv[bit]
                cur ^= 1 << bit

            if nulls is None:
                app(str(bc(acc >> W)))
            elif acc & mask:
                app("-1")
            elif not acc:
                app("0")
            else:
                app(str(min(map(bc, map((acc >> W).__xor__, nulls)))))

        ofd = _open(odir + "/" + fn[:-3] + ".out", _O_WR, 0o644)
        _write(ofd, ("\n".join(ans) + "\n").encode())
        _close(ofd)


if __name__ == "__main__":
    eg = _os.environ.get
    idir = eg("MAKEFUN_INPUT_DIR") or eg(b"MAKEFUN_INPUT_DIR") or "/input"
    odir = eg("MAKEFUN_OUTPUT_DIR") or eg(b"MAKEFUN_OUTPUT_DIR") or "/output"
    if isinstance(idir, bytes):
        idir = idir.decode()
    if isinstance(odir, bytes):
        odir = odir.decode()
    _solve_dir(idir, odir)
    _exit(0)
