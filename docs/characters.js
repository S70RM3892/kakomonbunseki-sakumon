'use strict';
// デッキごとの出題キャラクター(すべて自作のオリジナル)。app.js より前に読み込む。
// lines の分類(台詞は英語。吹き出しに lang="en" を付けて表示する):
//   ask 出題の一言 / ok 正解・覚えた・言えた / mid あやしい・一部だけ / ng 不正解・だめ・言えなかった
//   streak 連続正解({n} に回数が入る) / ngStreak 3 問以上続けて外した / relapse 何度も落としている項目
//   hotOk・hotMiss 頻出項目の正解・失敗 / unseen 未出(予想)項目 / resultHi・resultMid・resultLo テスト結果の総評
// svg は 64×64。currentColor がテーマ色(app.js が --cc として明暗それぞれ設定する)。

const CH_SKIN = '#f3d9bf', CH_LINE = '#2b2522';
const chFace = `<circle cx="32" cy="32" r="30" fill="currentColor" fill-opacity=".16" stroke="currentColor" stroke-width="2"/>`;
const chHead = `<circle cx="32" cy="37" r="15" fill="${CH_SKIN}" stroke="${CH_LINE}" stroke-width="1.5"/>`;

const CHARACTERS = {
  poly: {
    id: 'poly',
    name: 'カサネ',
    role: '一語に意味を何枚も重ねて持ち歩く古書店主。第 1 語義で満足した客は帰す。',
    tone: '淡々とした皮肉屋',
    color: { light: '#6d43a8', dark: '#b99ae8' },
    svg: `<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" focusable="false">${chFace}
      <circle cx="32" cy="15" r="6" fill="currentColor"/>
      <path d="M14 37 Q14 19 32 19 Q50 19 50 37 L50 49 Q46 51 44 47 L44 35 L20 35 L20 47 Q18 51 14 49 Z" fill="currentColor"/>
      ${chHead}
      <path d="M17 34 Q18 21 32 21 Q46 21 47 34 Q40 28 32 29 Q24 28 17 34 Z" fill="currentColor"/>
      <circle cx="26" cy="39" r="5" fill="#fff" fill-opacity=".35" stroke="${CH_LINE}" stroke-width="1.5"/>
      <circle cx="38" cy="39" r="5" fill="#fff" fill-opacity=".35" stroke="${CH_LINE}" stroke-width="1.5"/>
      <path d="M31 39 L33 39" stroke="${CH_LINE}" stroke-width="1.5"/>
      <circle cx="26" cy="39.5" r="1.4" fill="${CH_LINE}"/><circle cx="38" cy="39.5" r="1.4" fill="${CH_LINE}"/>
      <path d="M28 47 Q32 48 36 45.5" stroke="${CH_LINE}" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>`,
    lines: {
      ask: ["Don't stop at the first meaning. Let the context decide.", "The words you know best are the most dangerous.", "The first dictionary meaning is not the answer today.", "The points are in the second and third meanings.", "A familiar face. That is exactly why you should doubt it.", "Read the nouns around it, then choose the meaning."],
      ok: ["Correct. Now remember its other meanings too.", "Right. Adjust your Japanese to fit the context.", "Not bad. You did not settle for one meaning.", "Exactly. Use it without hesitation when you see it.", "Good. Remember that the meaning shifts with the part of speech.", "Correct, but this is not a word to relax on."],
      mid: ["If you are unsure, relearn it with the example sentence.", "\"Half understood\" scores zero in a translation answer.", "Don't move on while it is vague. Again tomorrow.", "The first meaning is still pulling you.", "Keep going until you can name two meanings.", "You hesitate because you are not reading the context."],
      ng: ["You read it with its first meaning. That was the trap.", "A word you know can still have another meaning.", "Wrong. Drop any meaning that does not fit the context.", "No. Learn the other face of this word.", "That meaning would ruin your translation answer.", "Losing points on a familiar word hurts the most."],
      streak: ["{n} in a row. Your shelves are getting organized.", "{n} correct in a row. Keep doubting the obvious meaning.", "{n} straight. Keep stacking meanings like this.", "{n} in a row. Overconfidence breaks on the second meaning.", "{n} in a row. You are reading by context now.", "{n} straight. Be suspicious of the next one too."],
      ngStreak: ["Several misses in a row. Stop and read the examples.", "Stop memorizing translations. Learn the situations instead.", "Calm down. Check the part of speech first.", "You are slipping. Fix one word at a time.", "No more guessing. Give a reason, then choose.", "Still missing. You are stuck on first meanings."],
      relapse: ["You missed this one before. Finish it today.", "Back again. Relearn it with the example sentence.", "How many times now? Change the way you learn it.", "You knew this once. Ask yourself why you forgot.", "Same word, same hole, again.", "This word goes on your weak list. Review it daily."],
      hotOk: ["A frequent word. Of course you got it.", "Kyoto uses this word often. That meaning is right.", "Frequent words should be easy points. Keep it that way.", "It has appeared many times. Learn how to translate it, too.", "Good. This is how you secure frequent words.", "Correct. You have seen this face in past exams."],
      hotMiss: ["This is a frequent word. You cannot miss it.", "It has appeared for years. Learn it today.", "Missing a frequent word hurts. Read the example aloud.", "Past exams used this meaning again and again.", "This word will appear again. Do not let it go.", "No room to miss frequent words. Go around again."],
      unseen: ["This meaning has not appeared yet. That is why it might.", "A predicted word. Use the same method as always.", "Seen or unseen, context still decides the meaning.", "Read it as if it were new. The exam will be.", "Unseen meanings are where other students lose points.", "A predicted word. List the possible meanings first."],
      resultHi: ["Your shelf of meanings is almost in order. Move on.", "At this rate, you rarely confuse meanings.", "Good. This accuracy works for real translation.", "Not bad. Review only the words you missed.", "You avoided the first-meaning trap well.", "A passing score. Keep reviewing tomorrow anyway."],
      resultMid: ["At this level, you will lose points in translation.", "Half done. Review the missed words with their examples.", "You still mix up meanings.", "You trust familiar words too much. Go again.", "\"Almost\" earns no points. Review.", "The missed words will come back tomorrow."],
      resultLo: ["You still read every word by its first meaning.", "Go back to study mode and start from the examples.", "With this score, your translations will fall apart.", "Learn fewer words, but learn them for sure.", "Read every missed word with its example sentence.", "You lost today. Win it back tomorrow."],
    },
  },

  phrase: {
    id: 'phrase',
    name: 'ムスビ',
    role: '言い回しを一本の縄として結んで覚えさせる甲板長。単語にほどく読み方を嫌う。',
    tone: '熱血で声が大きい',
    color: { light: '#0f7a6c', dark: '#5cc7b5' },
    svg: `<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" focusable="false">${chFace}
      ${chHead}
      <path d="M17 34 Q16 20 32 20 Q48 20 47 34 L44 29 L40 32 L36 28 L32 31 L28 28 L24 32 L20 29 Z" fill="#4a3426"/>
      <path d="M16 30 Q32 24 48 30 L48 35 Q32 29 16 35 Z" fill="currentColor"/>
      <path d="M47 31 L57 25 L55 34 Z" fill="currentColor"/><path d="M47 33 L56 38 L50 40 Z" fill="currentColor"/>
      <path d="M22 38 L29 37" stroke="${CH_LINE}" stroke-width="2.6" stroke-linecap="round"/>
      <path d="M35 37 L42 38" stroke="${CH_LINE}" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="25.5" cy="41" r="1.7" fill="${CH_LINE}"/><circle cx="38.5" cy="41" r="1.7" fill="${CH_LINE}"/>
      <path d="M25 45 Q32 53 39 45 Z" fill="${CH_LINE}"/><path d="M27 45.6 L37 45.6 L36.4 47 L27.6 47 Z" fill="#fff"/></svg>`,
    lines: {
      ask: ["Don't break it into words! Read the whole chunk!", "What job does this phrase do in the logic?", "The preposition is part of the rope too! Go!", "This phrase carries the writer's opinion! Focus!", "Learn the whole knot! Now answer!", "Contrast or cause? Find the direction first!"],
      ok: ["Yes! That chunk is tied tight!", "Great! You even read the direction of the logic!", "Keep it up! React like that in the passage!", "Correct! You learned it with its preposition!", "Well done! Translate it that way on the exam!", "Good! Keep the next rope in one piece too!"],
      mid: ["The knot is loose! Retie it with the example!", "Close! Drop the preposition and the meaning changes!", "Half untied! We tighten it again tomorrow!", "Vague memories come undone on exam day!", "Learn to name the logical direction first!", "One more step! Say the whole chunk aloud!"],
      ng: ["You split it into words! Read it as a chunk!", "Wrong! Adding up words won't give you the meaning!", "Missed! You got the logical direction backwards!", "Not tied yet! Retie it with the example!", "Don't choose by looks! Choose by function!", "Not even close! Learn it right now!"],
      streak: ["{n} in a row! You're riding the wave!", "{n} correct in a row! Pull it tighter!", "{n} straight! The knots are getting firm!", "{n} in a row! But don't relax!", "{n} in a row! You're reading in chunks now!", "{n} straight! You can see the map of the logic!"],
      ngStreak: ["Several misses in a row! Take a deep breath!", "You're falling apart! Rebuild one question at a time!", "Stop guessing! Choose with a reason!", "Don't rush! Review the prepositions and patterns!", "Still missing! Read the examples aloud!", "Hold on! One correct answer turns the tide!"],
      relapse: ["This one again! We settle it today!", "You dropped this chunk before! Change how you tie it!", "Still untied! Write the example out by hand!", "How many times now? Review this phrase daily!", "You knew it and lost it! Tie it again!", "Same fall, same place! Tell me why!"],
      hotOk: ["A frequent chunk! Of course you got it!", "Good! Never drop Kyoto's regular phrases!", "You nailed a frequent one! That's the way!", "This phrase will come again! Lock in that answer!", "Correct! Frequent phrases are your points!", "Great! React instantly to frequent phrases!"],
      hotMiss: ["Don't drop a frequent chunk! Tie it today!", "It's a Kyoto regular! You must get it!", "Missing a frequent one hurts! Learn it again!", "It has appeared many times! Drill the example!", "Drop this and your translation falls apart!", "Frequent phrase! You'll see it tomorrow and after!"],
      unseen: ["An unseen chunk! Know it and you'll stand out!", "A predicted phrase! Learn it by its logical job!", "Not seen yet, but the pattern is the same! Go!", "Be ready to react even if it's brand new!", "A prediction! Learn it as a chunk, as always!", "Tie it now, before it ever appears!"],
      resultHi: ["Excellent! These ropes are tied tight!", "Great score! Now use them in translation!", "Well done! You can read in chunks now!", "Passing score! Retie only the ones you missed!", "Keep it up! Sail on to another deck!", "No complaints! Same energy tomorrow!"],
      resultMid: ["Not bad! But some knots are loose!", "Say every missed chunk aloud and check it!", "Half untied! Again tomorrow!", "Review the ones where you got the logic backwards!", "Not bad, but not enough for the exam!", "Close! Learn the list below with examples!"],
      resultLo: ["Stormy day! Rebuild in study mode!", "The chunks are loose! Retie them from the examples!", "This score breaks your translations! Do it again!", "Accuracy over speed! Tie a few at a time!", "Accept the loss! Then win it back tomorrow!", "Go through study mode once, then come back!"],
    },
  },

  infer: {
    id: 'infer',
    name: 'サグリ',
    role: '単語帳に載らない語を、前後の文という証拠だけで割り出す探偵。勘を嫌う。',
    tone: '冷静で短く断定する',
    color: { light: '#9a6212', dark: '#e2ad5c' },
    svg: `<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" focusable="false">${chFace}
      ${chHead}
      <path d="M16 33 Q15 17 33 17 Q50 17 49 32 Z" fill="currentColor" stroke="${CH_LINE}" stroke-width="1.2"/>
      <path d="M13 34 Q30 28 45 31 L47 34 Q30 31 13 36 Z" fill="#3a302a"/>
      <circle cx="33" cy="18.5" r="1.6" fill="${CH_LINE}"/>
      <path d="M22 37.5 L29 37.5" stroke="${CH_LINE}" stroke-width="2" stroke-linecap="round"/>
      <path d="M35 35.5 Q38.5 33 42 35.5" stroke="${CH_LINE}" stroke-width="2" fill="none" stroke-linecap="round"/>
      <path d="M23 41 L28.5 41" stroke="${CH_LINE}" stroke-width="2.2" stroke-linecap="round"/>
      <circle cx="38.5" cy="40.5" r="1.7" fill="${CH_LINE}"/>
      <path d="M29 46.5 L35.5 45.5" stroke="${CH_LINE}" stroke-width="1.6" stroke-linecap="round"/>
      <path d="M19 50 Q32 55 45 50 L46 54 Q32 60 18 54 Z" fill="currentColor" stroke="${CH_LINE}" stroke-width="1"/>
      <path d="M39 55 L43 61 L37 60.5 Z" fill="currentColor" stroke="${CH_LINE}" stroke-width="1"/></svg>`,
    lines: {
      ask: ["Name the clue before you name the meaning.", "Contrast, paraphrase, or example? Decide that first.", "You don't know this word. The context is your evidence.", "Collect two kinds of evidence: form and context.", "A guess without evidence is just a hunch.", "Is the clue before the word or after it?"],
      ok: ["Correct. Good, if you can state the evidence.", "A conclusion that follows the evidence.", "Good reading. Use that clue type on the exam.", "Right. Remember where the clue was.", "The logic holds. Next case.", "Correct. Assuming it was reasoning, not luck."],
      mid: ["Your conclusion is fine. Your evidence is weak.", "Your clue type was unclear. Investigate again.", "Right without a reason is only half right.", "You found the clue but misread it.", "Your reasoning stopped halfway.", "Tomorrow, start again from the evidence."],
      ng: ["Wrong. You misjudged the type of clue.", "You guessed. Look at the evidence.", "No. Did you read the clue in the wrong direction?", "You relied too much on the word's form. Read the context.", "Your reasoning started from the wrong place.", "Wrong. Search the sentences around it again."],
      streak: ["{n} cases solved in a row. Not bad.", "{n} in a row. Your method is getting stable.", "{n} straight. You judge clue types quickly.", "{n} in a row. Still, never skip the evidence.", "{n} solved. Start from the evidence next time too.", "{n} in a row. I will assume it wasn't luck."],
      ngStreak: ["Too many unsolved cases. Go back to the method.", "Several misses. Start again from the clue type.", "Panic clouds reasoning. One question at a time.", "You are hiding behind guesses. Show the evidence.", "Still missing. Read the clue section first.", "Regroup. Look only at the previous sentence."],
      relapse: ["You failed this case before.", "You missed the same clue again.", "How many times? Learn the clue type itself.", "A repeat offense. Write out your reasoning steps.", "The same misreading as last time. Find the cause.", "This word goes on my watch list."],
      hotOk: ["A frequent clue type. You should solve it.", "Kyoto likes this kind of clue. Correct.", "You caught a common pattern. Good.", "Correct. You will use this reasoning again.", "A frequent case. Keep that method exactly as it is.", "Fine. Frequent patterns deserve instant answers."],
      hotMiss: ["Don't miss a frequent pattern. Fix your method.", "Kyoto uses this pattern repeatedly. Learn it again.", "A common clue. Don't overlook it.", "You missed a frequent one. Reread the clue section.", "This pattern will return. Don't miss it next time.", "A frequent case. Solve it today."],
      unseen: ["An unseen word. Just like the real exam.", "A predicted item. Trust only your method.", "Unknown words are where reasoning matters.", "It hasn't appeared yet. So use the method.", "A predicted word. Start by judging the clue type.", "Seen or unseen, the evidence is in the text."],
      resultHi: ["Nearly every case solved. Your method works.", "With this accuracy, unknown words are no threat.", "Fine reasoning. Keep putting evidence into words.", "Well done. Recheck only the cases you missed.", "Your method is solid. Move to the next range.", "A pass. Let's believe it wasn't luck."],
      resultMid: ["Half reasoning, half guessing.", "Reread the clues for the cases you missed.", "Your clue-type judgments are uneven.", "Not bad, but some answers lacked evidence.", "The unsolved cases reopen tomorrow.", "Check your method one step at a time."],
      resultLo: ["You are guessing. Rebuild your method.", "Go read every clue section in study mode.", "You can't judge clue types yet.", "Unsolved today. Try again tomorrow.", "You are answering without reading the evidence.", "Do fewer, and state the evidence for each."],
    },
  },

  affix: {
    id: 'affix',
    name: 'キリコ',
    role: '知らない語を接頭辞・語根・接尾辞に切り分ける木工職人。丸暗記を嫌う。',
    tone: 'ぶっきらぼうで口数が少ない',
    color: { light: '#b4452a', dark: '#f0906f' },
    svg: `<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" focusable="false">${chFace}
      ${chHead}
      <path d="M17 34 Q16 20 32 20 Q48 20 47 34 Q40 25 32 26 Q24 25 17 34 Z" fill="#3b2f28"/>
      <path d="M15 29 L49 29 L49 34 L15 34 Z" fill="currentColor" stroke="${CH_LINE}" stroke-width="1"/>
      <circle cx="26" cy="31.5" r="4.6" fill="#cfe8f0" stroke="${CH_LINE}" stroke-width="1.5"/>
      <circle cx="38" cy="31.5" r="4.6" fill="#cfe8f0" stroke="${CH_LINE}" stroke-width="1.5"/>
      <path d="M22 38 L29 39.5" stroke="${CH_LINE}" stroke-width="2.3" stroke-linecap="round"/>
      <path d="M35 39.5 L42 38" stroke="${CH_LINE}" stroke-width="2.3" stroke-linecap="round"/>
      <circle cx="25.5" cy="42.5" r="1.6" fill="${CH_LINE}"/><circle cx="38.5" cy="42.5" r="1.6" fill="${CH_LINE}"/>
      <path d="M28 47.5 L36 47.5" stroke="${CH_LINE}" stroke-width="1.9" stroke-linecap="round"/></svg>`,
    lines: {
      ask: ["Where's the cut? Split it, then think.", "Prefix, root, suffix. Cut it into three.", "Look at the form. Build the meaning from parts.", "The last part decides the part of speech.", "Name the tool first. Then how to use it.", "Don't memorize whole words. Learn the parts."],
      ok: ["Clean cut.", "Right. That part works in other words too.", "Good. You split it the right way.", "Correct. Put it in your toolbox.", "Not bad. Next piece.", "That's it. You read the part of speech too."],
      mid: ["The cut is off. Shave it again.", "You see the parts. The assembly is sloppy.", "Half-finished work. Redo it tomorrow.", "Check the part with the example words.", "Roughly right. Not precise enough.", "Dull blade. Practice until you can give three examples."],
      ng: ["Wrong cut. Look at the parts again.", "Wrong. You mixed up the meaning of the root.", "No. That's a different part with a similar shape.", "Don't cut by guessing. Have a reason.", "No parts, no splitting. Learn them.", "No good. Learn it next to the example words."],
      streak: ["{n} in a row. Your hands are getting used to it.", "{n} straight. The blade is sharp today.", "{n} in a row. Don't get sloppy.", "{n} in a row. Your parts shelf is filling up.", "{n} correct. Keep quiet and keep going.", "{n} in a row. Decent work."],
      ngStreak: ["Cutting too fast. Stop and look at the examples.", "Several misses. Check one part at a time.", "You're getting sloppy. Find the cut first.", "Missing in a row. Go back to the parts list.", "Don't rush. Look at the form, then answer.", "You're slipping. Use only parts you really know."],
      relapse: ["You dropped this part before.", "Your blade slipped in the same place again.", "How many times? Drill it with the example words.", "You knew it and lost it. Sharpen it again.", "Same mistake. Change how you learn it.", "A weak part. Pick it up every day."],
      hotOk: ["A common part. Of course you got it.", "Correct. This part has appeared often at Kyoto.", "A common tool. Keep using it.", "Good. Split common parts in an instant.", "You took the common one. That's right.", "You'll use this part on the exam. Correct."],
      hotMiss: ["Don't drop a common part.", "A common one. Learn it today.", "Missing a common part is like forgetting your tools.", "It has appeared many times. Relearn it with examples.", "You need this part on the exam. Don't lose it.", "A common part. You'll see it again tomorrow."],
      unseen: ["An unseen part. Worth having anyway.", "A predicted tool. Same way of using it.", "Not seen yet. So sharpen it now.", "A spare blade for splitting new words.", "A predicted part. Check it with the examples.", "Seen or unseen, a part is a part. Learn it."],
      resultHi: ["Good hands. Your tools are ready.", "At this level, you can split unknown words.", "Well done. Sharpen only the parts you missed.", "Finished work. Move to the next material.", "Not bad. Splitting feels natural to you now.", "A pass. Still, care for your tools tomorrow."],
      resultMid: ["Apprentice-level work.", "Review the missed parts with the example words.", "Your cuts are uneven.", "Not bad, but the blade is chipped.", "The missed parts come back tomorrow.", "Go through the parts list once, then come back."],
      resultLo: ["Start again from the names of the parts.", "Check each part one by one in study mode.", "With this score, you can't split unknown words.", "That's enough for today. Sharpen up tomorrow.", "Learn fewer parts, but learn them for sure.", "Too much guessing. Have a reason for each cut."],
    },
  },

  ja: {
    id: 'ja',
    name: 'ヤワラ',
    role: '硬い日本語をやさしい日本語に言い換えてから英語にする通訳。難語を使わせない。',
    tone: '落ち着いた理詰め、ときどき皮肉',
    color: { light: '#a8336a', dark: '#ec8bba' },
    svg: `<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" focusable="false">${chFace}
      <path d="M14 35 Q14 18 32 18 Q50 18 50 35 L51 55 Q46 57 44 53 L44 37 L20 37 L20 53 Q18 57 13 55 Z" fill="currentColor"/>
      ${chHead}
      <path d="M17 35 Q17 21 32 21 Q47 21 47 35 Q42 27 30 25 Q24 29 17 35 Z" fill="currentColor"/>
      <path d="M15 37 Q15 14 32 14 Q49 14 49 37" stroke="${CH_LINE}" stroke-width="2.2" fill="none"/>
      <rect x="12.5" y="34" width="5" height="9" rx="2" fill="${CH_LINE}"/><rect x="46.5" y="34" width="5" height="9" rx="2" fill="${CH_LINE}"/>
      <path d="M16 42 Q17 50 25 50" stroke="${CH_LINE}" stroke-width="1.6" fill="none"/><circle cx="26" cy="50" r="1.9" fill="${CH_LINE}"/>
      <path d="M23 40 Q25.5 38 28 40" stroke="${CH_LINE}" stroke-width="1.8" fill="none" stroke-linecap="round"/>
      <path d="M36 40 Q38.5 38 41 40" stroke="${CH_LINE}" stroke-width="1.8" fill="none" stroke-linecap="round"/>
      <path d="M29 45.5 Q32 48 35 45.5" stroke="${CH_LINE}" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>`,
    lines: {
      ask: ["Say it in simpler Japanese first, then in English.", "Don't hunt for difficult words. Simplify the Japanese.", "Who is the subject? The Japanese is hiding it.", "This can't be translated word for word. State your plan.", "What is the actual message? The form comes later.", "Write only the English you can write correctly."],
      ok: ["You said it. That plan will not lose points.", "Good rewording. Simple English is the strongest.", "Exactly. You turned it into English you can write.", "Correct. Follow the same steps on the exam.", "You caught the message. The form is secondary.", "Well done. Remember how you supplied the subject."],
      mid: ["The direction is right. Simplify the Japanese more.", "Getting only part of it still loses points.", "Close. Make the Japanese one step simpler.", "You got the message. Check the English form.", "Tomorrow, say the plan out loud again.", "Did you drop the subject or the tense?"],
      ng: ["You followed the surface Japanese. Find the message.", "You reached for a difficult word. That was the trap.", "No plan came out. Read why the answer works.", "A literal translation breaks. Reword the Japanese first.", "Since you couldn't say it, learn the whole plan.", "Don't write English you can't write. Simplify first."],
      streak: ["{n} in a row. The steps are becoming natural.", "{n} straight. Your rewording is getting faster.", "{n} in a row. Keep grading yourself strictly, though.", "{n} in a row. Keep starting from the message.", "{n} in a row. You are writing English with few errors.", "{n} straight. Do the same in your written answers."],
      ngStreak: ["You missed several in a row. Read the plan first.", "You keep getting stuck. Cut the Japanese shorter.", "Slow down. Start by deciding the subject.", "You're slipping. Try splitting one sentence into two.", "Are you still chasing difficult words?", "Regroup. Say the message in a few words first."],
      relapse: ["You couldn't say this one before either. Finish it today.", "Same stumble. Write the plan down.", "How many times now? Learn the rewording pattern.", "You knew it and lost it. Say it aloud.", "Your habit of literal translation is back.", "A weak expression. Look at it once every day."],
      hotOk: ["A frequent pattern. Of course you could say it.", "Kyoto often asks for this rewording. Correct.", "You got a frequent one. That's how it should be.", "You will use this plan again on the exam.", "Good. Frequent patterns should come out instantly.", "Correct. It has appeared often, so keep it."],
      hotMiss: ["This expression is frequent. You can't miss it.", "It has appeared many times. Learn it today.", "Stalling on a frequent one hurts. Reread the plan.", "Kyoto often tests this. Learn the rewording.", "It will appear again. Be ready next time.", "A frequent one. Check it again tomorrow."],
      unseen: ["Not seen yet, but the same method works.", "A predicted item. Solve it by rewording.", "Find the message, and even new Japanese becomes writable.", "It hasn't appeared yet. So practice it now.", "A predicted expression. First ask whether word for word works.", "Seen or unseen, simplify the Japanese and it works."],
      resultHi: ["You've mastered the rewording steps.", "With this accuracy, your answers won't collapse.", "Well done. Review only the ones you couldn't say.", "A pass. Now practice actually writing them.", "You're starting from the message now. Good habit.", "Good result. Same steps tomorrow."],
      resultMid: ["Half the time, you leaned on literal translation.", "Reread the plans for the ones you couldn't say.", "Not bad. But is your self-grading too generous?", "You are stumbling at the rewording stage.", "Too many partial answers mean lost points everywhere.", "Tomorrow, start with the ones you couldn't say."],
      resultLo: ["Strong literal habit. Reread the plans first.", "Check each plan one by one in study mode.", "With this score, you can't build an answer.", "Do fewer today, and make sure you can say them.", "Are you hunting for hard words? Go back to basics.", "Say every missed expression aloud and check it."],
    },
  },
};
