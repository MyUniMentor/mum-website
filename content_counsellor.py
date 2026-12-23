# The main "career counsellor" landing page (/career-counsellor).
# Facts here must stay true to what MyUniMentor offers (see services-students in build.py). No fees, salaries or rankings.

TITLE = 'Career Counsellor for Class 11–12, Online | MyUniMentor'
DESC = ('Talk to a career counsellor for Class 11–12, online across India or in person in Dehradun and Saharanpur. '
        'First 1-on-1 session free. Stream, course and college.')
H1 = 'Career counsellor for Class 11–12 students, online across India'
LEDE = ('One-on-one career counselling for students and parents: choose the right stream, course, entrance exams and university, '
        'with a counsellor who looks at your interests, marks and budget, not hearsay. The first session is free for Class 11–12 students.')


def body(school_count, uni_count):
    return f'''
<h2>What a career counsellor does for you</h2>
<p>A career counsellor helps you make three decisions that shape the next ten years: which stream to take after Class 10, which course to study after Class 12, and which university to apply to. A good counsellor does not hand you a list of “top careers”. They start with you: what you enjoy, what you are good at, the marks you are likely to get, the entrance exams you can realistically prepare for, and what your family can afford. Then they turn that into a plan you can act on.</p>
<p>At MyUniMentor, every session is one-on-one. Parents are welcome to join, and we encourage it, because the best decisions are the ones the whole family understands.</p>

<h2>Who this is for</h2>
<ul>
  <li><strong>Class 11 and 12 students</strong> who want to pick a course and a university with confidence. Your first one-on-one session is free.</li>
  <li><strong>Class 9 and 10 students</strong> choosing a stream for Class 11. Start with our <a href="stream-after-class-10.html">guide to choosing a stream after Class 10</a> and the <a href="psychometric-test.html">psychometric test</a>, which suggests the stream that fits your results.</li>
  <li><strong>Parents</strong> who want honest answers about courses, entrance exams, private and government universities, and what each path really involves.</li>
</ul>

<h2>How a counselling session works</h2>
<ol>
  <li><strong>Book a time.</strong> Fill the form below, or call or WhatsApp us on <a href="tel:+917417557070">+91 74175 57070</a>. We call you back to fix a slot that suits you, online or in person.</li>
  <li><strong>We get to know the student.</strong> Interests, favourite subjects, strengths, marks, goals and any worries. If you have taken our free <a href="career-check.html">career check</a> or the psychometric test, bring the result and we will go through it with you.</li>
  <li><strong>We build the plan.</strong> The stream or course options that fit, the entrance exams for each, their dates from our <a href="exam-calendar.html">entrance exam calendar</a>, and a shortlist of universities that match your marks, interests and budget.</li>
  <li><strong>We stay with you.</strong> Help with entrance exam registrations, applications and admission steps, so nothing important is missed.</li>
</ol>

<h2>What you leave with</h2>
<ul>
  <li>A clear answer to “what should I study next?”, with the reasons behind it.</li>
  <li>The entrance exams that matter for your path, and when they happen.</li>
  <li>A realistic university shortlist, with a backup plan.</li>
  <li>Next steps for the coming months, written down so the whole family is on the same page.</li>
</ul>

<h2>Online or in person</h2>
<p>We counsel students <strong>online anywhere in India</strong>, over a video or phone call, so where you live does not limit the guidance you get. In <a href="career-counselling-dehradun.html">Dehradun</a> and <a href="career-counselling-saharanpur.html">Saharanpur</a> you can also meet us in person, and we run free career seminars in {school_count} partner schools there.</p>

<h2>When to talk to a career counsellor</h2>
<ul>
  <li><strong>Class 10:</strong> before you choose PCM, PCB, Commerce or Humanities. Changing stream later is hard, so this is the decision to get right first.</li>
  <li><strong>Class 11:</strong> the best time to plan entrance exams such as JEE, NEET, CUET or CLAT, while there is still time to prepare properly.</li>
  <li><strong>Class 12:</strong> when registrations open and you need to decide which courses and universities to apply to. See which registrations are open on our <a href="exam-calendar.html">exam calendar</a>.</li>
  <li><strong>Any time you feel stuck,</strong> or when what you want and what your family expects do not match.</li>
</ul>

<h2>Where each stream can take you</h2>
<p>This is the overview we start from in a session. Your counsellor then narrows it down to what fits you.</p>
<ul>
  <li><strong>Science (PCM):</strong> engineering through JEE Main and state or university tests, computer science and data, architecture, pure sciences, and Navy or Air Force entry through NDA. See <a href="btech-cse-after-12th.html">B.Tech CSE after 12th</a> and <a href="bca-after-12th.html">BCA after 12th</a>.</li>
  <li><strong>Science (PCB):</strong> MBBS and BDS through NEET UG, and many paths beyond them, such as pharmacy, nursing, allied health, biotechnology and agriculture. See <a href="careers-after-pcb-beyond-mbbs.html">careers after PCB beyond MBBS</a>.</li>
  <li><strong>Commerce:</strong> B.Com, BBA, CA, economics and finance, and integrated management programmes through IPMAT. See <a href="bcom-hons-after-12th.html">B.Com (Hons)</a>, <a href="bba-after-12th.html">BBA</a> and <a href="bba-vs-bcom.html">BBA vs B.Com</a>.</li>
  <li><strong>Humanities:</strong> law through CLAT and AILET, psychology, journalism and media, languages, and the social sciences. See <a href="law-after-12th.html">law after 12th</a>.</li>
  <li><strong>Open to every stream:</strong> design through NID, NIFT and UCEED, law, many management programmes, and most courses through CUET. See <a href="nid-nift-uceed-2027-compared.html">NID, NIFT and UCEED compared</a>.</li>
</ul>

<h2>Common questions we help with</h2>
<ul>
  <li>Which stream suits me after Class 10?</li>
  <li>Should I prepare for JEE or NEET, or look at other courses too? Read about <a href="careers-after-pcb-beyond-mbbs.html">careers after PCB beyond MBBS</a> and <a href="engineering-branches-explained.html">engineering branches</a>.</li>
  <li>B.Tech, BCA, BBA, B.Com, law or design: which course fits me? Our <a href="courses.html">course guides</a> explain each one.</li>
  <li>Which universities should I apply to, and what is my backup plan?</li>
  <li>How do I prepare for CUET? Start with our <a href="cuet-guide-class-12.html">CUET guide</a>.</li>
</ul>

<h2>How to choose a good career counsellor</h2>
<p>Whoever you choose, ask these questions first:</p>
<ul>
  <li><strong>Do they listen before they advise?</strong> A good counsellor spends most of the first session understanding the student.</li>
  <li><strong>Do they explain the reasons?</strong> You should understand why a stream or course is suggested, not just be told.</li>
  <li><strong>Do they give you a backup plan?</strong> Entrance exams are uncertain. A plan with only one route is not a plan.</li>
  <li><strong>Do they use real dates and facts?</strong> Exam dates and eligibility should come from official sources, not memory.</li>
  <li><strong>Do they involve parents?</strong> Decisions stick when the family understands them.</li>
</ul>
<p>Before you sign up anywhere, read our list of <a href="questions-to-ask-a-university.html">questions to ask a university</a> too.</p>

<h2>Why students choose MyUniMentor</h2>
<ul>
  <li><strong>Experience:</strong> our founder, Om Garg, has counselled 500+ students one-on-one and run 100+ career seminars, reaching more than 10,000 students over 5+ years.</li>
  <li><strong>Schools trust us:</strong> we work with {school_count} schools in Dehradun and Saharanpur and with {uni_count} partner universities. See our <a href="network.html">network</a>.</li>
  <li><strong>Founder-led:</strong> MyUniMentor is run by its founder, <a href="omgarg.html">Om Garg</a>.</li>
  <li><strong>Honest, student-first advice:</strong> we tell you what fits, including routes that are not the most popular ones.</li>
  <li><strong>Free tools to start with:</strong> the <a href="career-check.html">career check</a>, the <a href="exam-calendar.html">entrance exam calendar</a> with reminders in your free account, and our <a href="blog.html">guides</a>.</li>
</ul>
<p>Read what students and parents say on our <a href="testimonials.html">testimonials page</a>, then <a href="#enquire">book your free session</a>.</p>
'''


FAQ = [
    ('Is career counselling free?', 'Yes. Your first one-on-one counselling session is free for Class 11–12 students.'),
    ('Is the counselling online or in person?', 'Both. We counsel students online anywhere in India, and in person in Dehradun and Saharanpur.'),
    ('Can parents join the session?', 'Yes, parents are welcome and encouraged to join.'),
    ('Can a Class 10 student get career counselling?', 'Yes. Class 9 and 10 students can take our psychometric test, which suggests the Class 11 stream that fits their results, and can book a session with us to talk it through.'),
    ('How do I book a session?', 'Fill the form on this page, or call or WhatsApp +91 74175 57070. We call you back to fix a time.'),
    ('What should I bring to the session?', 'Your latest marks, a list of subjects you enjoy, and any courses or universities you are already thinking about. If you have taken our career check or psychometric test, bring the result.'),
]
