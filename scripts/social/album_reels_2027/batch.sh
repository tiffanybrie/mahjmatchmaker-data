for s in $(python3 -c "from mk import ORDER;print(*ORDER)"); do
 D=/home/claude/mahjmatchmaker-data/assets/social/album-reels-2027/$s
 [ -f $D/preflight.json ] && continue
 while ! grep -q close0 app/$s/meta.json 2>/dev/null || [ ! -f tall/$s.jpg ]; do [ -f skip-$s ] && continue 2; sleep 10; done
 python3 cov.py $s >> cov.log 2>&1; python3 full.py $s
done
