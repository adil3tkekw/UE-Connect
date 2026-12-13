# ---------- OVERVIEW ----------
page("index.html","Overview",f'''
<section class="hero"><div><span class="pill">CS 350 · Intro to HCI</span><span class="pill">Fall 2026</span>
<h1>UE Connect</h1><p style="font-size:22px"><b>Changing lives, one connection at a time.</b></p>
<p>A lightweight campus app that turns "I wish I had someone to go with" into a plan, a place and a few new people.</p>
<p style="margin-top:16px">Hriddhan (Ray) Gupta · Adilet Sharshekeev · Bakhrom Nasurullaev<br>University of Evansville</p></div>
<img src="assets/hero.png" alt="UE Connect final design: welcome and sign-in, profile setup, home feed, activity details and create activity screens"></section>
<h2>Teaser video</h2>
{yt('DbCva-w1u48','UE Connect teaser video')}
<h2>Summary</h2>
<p>University of Evansville students living on campus say they are fairly connected, yet more than three quarters wanted someone to join them for casual hanging out. The problem is not a lack of friends; it is the effort and awkwardness of finding someone free right now. Today that happens through direct texts, group chats and Instagram, which work well for people you already know and poorly for everyone else.</p>
<p>Our solution, UE Connect, is a UE-only mobile web app built around one loop: post or join an activity, then meet in person. Students browse activities and people on an Explore tab, see who is hosting and what to expect, join in a tap, and post their own activity with a time, place and number of open spots. The app deliberately stays small so people spend their time at the activity, not in the app.</p>
<p>We researched with a 30-student survey, wrote six tasks and sketched three directions, built a paper prototype, ran a heuristic evaluation and two rounds of usability testing, and refined the design in Figma. Ray led interest circles and safety, Adilet led usability testing, the Figma prototypes and the Home/Explore structure, and Bakhrom led the activity-creation flow and the promotional video; all three built, tested and wrote together.</p>
<div class="toc">
<a href="research.html"><b>1 · Problem &amp; Research</b><span>Why it matters for digital wellbeing, survey of 30 students, three themes</span></a>
<a href="design.html"><b>2 · Design Exploration</b><span>Six tasks, three starting directions, two chosen tasks, storyboards</span></a>
<a href="prototyping.html"><b>3 · Prototyping &amp; Iteration</b><span>Paper prototype, heuristic evaluation, two test rounds, five changes</span></a>
<a href="final.html"><b>4 · Final Design</b><span>Interactive Figma prototype, walkthrough video, annotated screens</span></a>
<a href="reflection.html"><b>5 · Reflection</b><span>Team reflection and one reflection per member</span></a>
<a href="team.html"><b>6 · Team</b><span>Who we are, roles and our AI use statement</span></a></div>
''')

# ---------- RESEARCH ----------
page("research.html","Problem & Research",f'''
<h1 class="pg">Problem &amp; Research</h1><p class="lead">Students are not short of friends. They are short of an easy way to find someone available right now.</p>
<h2>The problem and why it matters for digital wellbeing</h2>
<p>Our users are University of Evansville undergraduates who live on campus, including freshmen, transfers and international students who are still building a circle, and upperclassmen whose circle is established but busy. Residence life, student organizations and administrators care about the same outcome: students who feel they belong.</p>
<p>For digital wellbeing the question is what technology should do here. Most social apps are designed to keep you scrolling. We want the opposite: a tool that gets a student off the screen and into a real, low-pressure, face-to-face activity as quickly as possible, and that respects privacy, safety and attention along the way.</p>
<h3>Positive aspects of existing practice we want to keep</h3>
<div class="grid g3">
<div class="card"><b>Direct texting works.</b><br>It was the most common way students reach people they know. UE Connect should hand people off to a conversation, not replace it.</div>
<div class="card"><b>Existing circles are strong.</b><br>Over 95% described their social engagement as moderate to very established. We support friends rather than treat them as a problem.</div>
<div class="card"><b>Familiar channels.</b><br>Group chats and Snapchat are common, and Instagram was selected by 31.8%. These are where invitations already live, so our flow stays short and simple.</div></div>
<h2>Research participants and methods</h2>
<div class="grid g3">
<div class="card"><div class="stat">30<small>UE students surveyed</small></div></div>
<div class="card"><div class="stat">5–8 min<small>anonymous online survey</small></div></div>
<div class="card"><div class="stat">QR code<small>shared on campus to reach residents</small></div></div></div>
<p style="margin-top:14px">We wrote a research plan first (what we needed to learn, who to ask, how to keep it anonymous), then ran a survey on social engagement, how students currently arrange activities, comfort with unfamiliar peers, what they want to know before joining, and what would put them off an app. We then worked through a task analysis of how students find activity partners today.</p>
<h2>Findings</h2>
<div class="grid g4">
<div class="card"><div class="stat">95%+</div><small>rate their social engagement moderate to very established</small></div>
<div class="card"><div class="stat">77%+</div><small>wanted someone to join them for casual hanging out</small></div>
<div class="card"><div class="stat">31.8%</div><small>use Instagram to arrange things; direct texting is most common</small></div>
<div class="card"><div class="stat">Moderate</div><small>comfort with unfamiliar peers</small></div></div>
<p style="margin-top:14px">Students also told us what they want to see before joining (the activity, the organizer's name, shared interests and mutual connections), that personal safety is a concern, that complicated interfaces and unwanted notifications would make them quit, and that they would avoid an app if too few others used it.</p>
<h2>Three themes that shaped the tasks we chose</h2>
<div class="grid g3">
<div class="card"><h3><span class="num">1</span>Availability is not friendship</h3><p>Established connections do not remove the problem of finding someone free today. So the design starts from <i>what is happening and who is open</i>, not from building a friend list. <b>Tasks:</b> find and connect (Task 1), post or join an activity (Task 4).</p></div>
<div class="card"><h3><span class="num">2</span>Trust and information drive willingness</h3><p>Students will meet an unfamiliar peer only if they can see who is hosting, what it is and who else is going, and if safety tools exist. <b>Tasks:</b> activity and organizer details, UE-only sign-in, privacy and safety.</p></div>
<div class="card"><h3><span class="num">3</span>Simple, and busy enough</h3><p>Complexity and empty feeds both make students leave. The interface has to be small, notifications light, and the first screen useful even before many people join. <b>Tasks:</b> chat kept simple; a tight Explore feed.</p></div></div>
<h2>Selected evidence</h2>
<div class="grid g2">
<blockquote><b>From the survey:</b> more than 77% of students said they wanted someone to join them for casual hanging out, even though more than 95% described their social engagement as moderate to very established.</blockquote>
<blockquote><b>From the survey:</b> the details students wanted before joining were the activity, the organizer's name, shared interests and mutual connections. This became the content of our activity card.</blockquote>
<blockquote><b>From our first test users, in their own words (paraphrased from interview notes):</b> one student said campus activities feel boring and he has not wanted to do something when he had no one to go with; another finds things through Instagram and friends and said his friends are sometimes busy; a third rarely opens UEngage.</blockquote>
<blockquote><b>From the survey:</b> students said they would avoid an app that is complicated, sends unwanted notifications or has too few active users. These became our rules to keep the app small and to drop the swipe-based mode.</blockquote></div>
''')

# ---------- DESIGN ----------
page("design.html","Design Exploration",f'''
<h1 class="pg">Design Exploration</h1><p class="lead">From six tasks and three different ideas to one design and two tasks worth building.</p>
<h2>Six tasks</h2>
<p>We wrote tasks that say what a student needs to get done, not how, so several designs could be tried against them.</p>
<table><tr><th>#</th><th>Task</th><th>Why</th></tr>
<tr><td>1</td><td>Find and connect with other students through shared interests and campus activities</td><td>Core of the problem (themes 1 and 2)</td></tr>
<tr><td>2</td><td>Chat simply with someone you have connected with</td><td>Hand-off to the way students already talk</td></tr>
<tr><td>3</td><td>See activity and organizer details before deciding</td><td>Information builds trust</td></tr>
<tr><td>4</td><td>Post or join a campus activity and make clear participation arrangements</td><td>Repeated, long-lived, drives real meetups</td></tr>
<tr><td>5</td><td>Sign in as a verified UE student</td><td>Safety, but a one-time event</td></tr>
<tr><td>6</td><td>Control privacy, including who can find or message me</td><td>Safety and comfort</td></tr></table>
<h2>Three starting directions</h2>
<p>Each of us sketched our own direction, so the ideas came from different mental models of the problem.</p>
<div class="grid g3">
<div class="card"><h3>Adilet: Home and Explore</h3><p>A home feed plus an Explore area where students browse activities and search for people by interest. Strong at Task 1.</p></div>
<div class="card"><h3>Bakhrom: Activity creation</h3><p>A flow centered on posting an activity with place, time and open spots, then tracking who joined. Strong at Task 4.</p></div>
<div class="card"><h3>Ray: Circles and safety</h3><p>Interest circles that group students by what they like, plus safety and privacy features. Strong at tasks 2, 3 and 6. A swipe-based "Blitz" mode was also explored.</p></div></div>
<h3>Ideation sheet</h3>
{fig("ideation.jpg","Our team ideation sheet: a grid of ideas and quick interface sketches for helping students find people and activities.")}

<h2>Why this direction and these two tasks</h2>
<p>We combined the strongest parts of all three: Adilet's Home/Explore structure and people search, Bakhrom's activity-creation flow, and Ray's interest circles and safety features. The merged design is a lightweight middleman: quick to understand, so students spend less time in the app and more time at the activity.</p>
<p><b>Why Tasks 1 and 4.</b> Together they are the app's core loop: students discover people and activities, then turn that into an in-person meeting that can lead to friendships. They are repeated, they are non-trivial, and they cover both sides of the same experience (the joiner and the organizer). The other tasks support the loop rather than define it. Chat is quick and basic, activity details help a student decide whether to join, and sign-in is a one-time event.</p>
<p><b>Why we dropped swipe mode.</b> Another group told us it would be confusing and too much at the start, and it would look empty at launch when few activities exist. Our research said simplicity matters more than extra features, so we cut it.</p>
<h2>Storyboards</h2>
<p>One storyboard per task, following the same two students and the same Carson Center basketball game from both sides.</p>
<div class="grid g2">
{fig("sketch-task1.jpg","Task 1 sketch storyboard: a student finds a basketball activity, checks the organizer and participants, and connects with peers.","Hand-drawn storyboard for Task 1")}
{fig("sketch-task4.jpg","Task 4 sketch storyboard: the organizer posts an activity, shares time, place and open spots, and confirms who is coming.","Hand-drawn storyboard for Task 4")}</div>
<h3>Cleaned-up storyboards with captions</h3>
<div class="grid">
{fig("story-task1.jpg","Task 1, find and connect with someone new: a student looking for people to play with opens UE Connect, finds a basketball activity, checks who is hosting and joining, and connects.")}
{fig("story-task4.jpg","Task 4, post an activity and others join: an organizer posts an activity with a time, place and number of open spots, and people join and message to confirm.")}</div>
''')

# ---------- PROTOTYPING ----------
page("prototyping.html","Prototyping & Iteration",f'''
<h1 class="pg">Prototyping &amp; Iteration</h1><p class="lead">Paper first, then a heuristic evaluation, then two rounds of testing with real students.</p>
<h2>Paper prototype</h2>
<p>We built a phone-sized paper prototype with sticky-note states for the two primary tasks. Task 1: join Basketball Night at Carson Center and connect with the host (Roman) and another participant (Bakhrom). Task 4: post "Ping Pong at Hale Hall" for four people.</p>
{fig("overview.jpg","The whole paper prototype: screens for Task 1 (left) and Task 4 (right), with sticky notes for states and errors.")}
<h3>Task 1 walkthrough (join and connect)</h3><div class="phones"><img src="assets/t1-0.jpg" alt="Task 1 screen 1"><img src="assets/t1-1.jpg" alt="Task 1 screen 2"><img src="assets/t1-2.jpg" alt="Task 1 screen 3"><img src="assets/t1-3.jpg" alt="Task 1 screen 4"><img src="assets/t1-4.jpg" alt="Task 1 screen 5"></div>
<h3>Task 4 walkthrough (post an activity)</h3><div class="phones"><img src="assets/t4-0.jpg" alt="Task 4 screen 1"><img src="assets/t4-1.jpg" alt="Task 4 screen 2"><img src="assets/t4-2.jpg" alt="Task 4 screen 3"><img src="assets/t4-3.jpg" alt="Task 4 screen 4"></div>
<p style="margin-top:12px">The prototype also showed error handling: a required-field prevention state, a recovery path to edit or cancel an activity, an empty state in place of a blank screen, and a capacity counter that stops at the open-spot limit.</p>
<div class="grid g2" style="margin-top:12px">{yt("6dAMoeYszks","Paper prototype Task 1 walkthrough")}{yt("7ashVQhAduM","Paper prototype Task 4 walkthrough")}</div>
<h2>Heuristic evaluation</h2>
<p>Two evaluators outside the team, Noel and Abdo, reviewed the paper prototype against Nielsen's heuristics. They found that:</p>
<ul><li>Users would benefit from a green or red <b>active dot</b> showing who is available now (visibility of system status).</li>
<li>Each activity should carry an <b>icon</b> so people can recognize its type instead of reading it (recognition over recall).</li>
<li>The <b>transitions between messages and home</b> were unclear.</li></ul>
<h2>Usability testing, round 1 (paper prototype)</h2>
<table><tr><th>Participant</th><th>What happened</th></tr>
<tr><td>Spencer</td><td>Could not work out how to connect with a participant, because only the host had a + button.</td></tr>
<tr><td>Xandre</td><td>Found "people needed" confusing, and opening the chat took over the whole screen.</td></tr>
<tr><td>Jacob</td><td>No major issues.</td></tr></table>
<p style="margin-top:12px">Method: each participant worked through the scenario on the paper prototype while we recorded, after signing our usability testing and video recording consent form.</p>
<h2>Usability testing, round 2 (Figma prototype)</h2>
<table><tr><th>Participant</th><th>Background</th><th>Task 1</th><th>Task 4</th><th>Notes</th></tr>
<tr><td>Rusty</td><td>Senior, Computer Science</td><td>5/5</td><td>5/5</td><td>No problems</td></tr>
<tr><td>Azim</td><td>Senior, Economics and Business Analytics</td><td>5/5</td><td>5/5</td><td>The Explore icon looks like Search</td></tr>
<tr><td>Alexandre</td><td>Senior, Statistics and Data Science</td><td>5/5</td><td>5/5</td><td>No problems</td></tr></table>
<p style="margin-top:12px">Ratings are the 1 to 5 scores given for each task. Recordings: <a href="https://youtu.be/44mgttofS2c">Rusty Task 1</a>, <a href="https://youtu.be/14PGvQVGu5U">Rusty Task 4</a>, <a href="https://youtu.be/esCsmpsxQo0">Azim</a>, <a href="https://youtu.be/TIHV4UAIaq8">Alexandre</a>.</p>
<h2>Five before-and-after changes</h2>
<div class="grid g2">
{ba(1,"Connecting was hidden","Spencer could not find how to connect; only the host had a +.","+ appeared only beside the host.","A + Connect button sits next to every person, with a short hint explaining it.")}
{ba(2,"&quot;People needed&quot; was confusing","Xandre did not understand it, and could not tell what number to enter.","A &quot;People needed&quot; field.","&quot;Available spots&quot;, a minus/plus stepper limited to 1 to 19.")}
{ba(3,"Chat took over the screen","Xandre opened chat and lost the activity he was looking at.","Chat opened full screen.","Chat is a small button; the activity stays on screen.")}
{ba(4,"Edit and cancel were risky and vague","<i>(team to confirm)</i> on paper, edit and cancel existed only as a recovery note, and it was not clear who would be told.","Edit and cancel were inline.","Edit and Cancel have their own screens, with Discard and a confirm step showing who gets notified.")}
{ba(5,"Navigation changed between screens","Evaluators found unclear transitions between messages and home, and screens used different headers and tabs.","Headers and tabs differed between Task 1 and Task 4.","One consistent top bar and bottom tabs: Explore, Create, Profile.")}</div>
<h2>A larger insight that changed the design</h2>
<div class="card"><p><b>Insight: simplicity is the product.</b> The round 1 problems were all the same problem. The app asked people to learn something (who can connect, what a field means, how to leave a chat) when the point is to stop using the phone and go to the activity. We stopped adding clever features and made the structure itself predictable: every person gets the same connect button, every screen has the same bars, and chat is one tap but never in the way. The same reasoning had already led us to drop swipe mode in 2e. It shaped the larger revision from the paper prototype to the consistent Figma design.</p></div>
''')

# ---------- FINAL ----------
FIG="https://www.figma.com/proto/N9TaEZj54U2QSC1QMAVSvg/UE-Connect"
T1=FIG+"?node-id=59-497&starting-point-node-id=59-497&scaling=contain"
T4=FIG+"?node-id=63-1099&starting-point-node-id=63-1099&scaling=contain"
page("final.html","Final Design",f'''
<h1 class="pg">Final Design</h1><p class="lead">A small, predictable app with the same navigation on every screen.</p>
<h2>Interactive prototypes</h2>
<p>Click through the real Figma prototypes below, one for each primary task. If an embed does not load, open it in Figma: <a href="{T1}">Task 1</a> · <a href="{T4}">Task 4</a>.</p>
<div class="grid g2">
<div><h3 style="margin-top:0">Task 1: join an activity and connect</h3><div class="figma"><iframe src="https://embed.figma.com/proto/N9TaEZj54U2QSC1QMAVSvg/UE-Connect?node-id=59-497&starting-point-node-id=59-497&scaling=contain&hide-ui=1&embed-host=share" title="UE Connect prototype, Task 1" allowfullscreen loading="lazy"></iframe></div></div>
<div><h3 style="margin-top:0">Task 4: post an activity and track who joins</h3><div class="figma"><iframe src="https://embed.figma.com/proto/N9TaEZj54U2QSC1QMAVSvg/UE-Connect?node-id=63-1099&starting-point-node-id=63-1099&scaling=contain&hide-ui=1&embed-host=share" title="UE Connect prototype, Task 4" allowfullscreen loading="lazy"></iframe></div></div></div>
<h2>Scenario walkthrough video</h2>
<p>Both primary tasks, start to finish: a student joins Basketball Night and connects with the host, then an organizer posts an activity and manages who joins.</p>
<figure><video controls preload="metadata" poster="assets/walkthrough-poster.jpg" style="width:100%;height:auto;display:block;border-radius:14px;background:#000"><source src="assets/walkthrough.mp4" type="video/mp4">Your browser cannot play this video. <a href="assets/walkthrough.mp4">Download the walkthrough (MP4)</a>.</video><figcaption>Narrated walkthrough of both tasks, 3 minutes.</figcaption></figure>
<h2>Annotated key screens</h2>
<p>These screens are from the final Figma prototype. Each note says what we decided and why.</p>
<h3>Task 1: join an activity and connect</h3>
<div class="shots">
<figure class="shot"><img src="assets/s-explore.jpg" alt="Explore" loading="lazy"><figcaption><b>Explore.</b> One search bar, four filter chips and an &quot;Up next for you&quot; list. Spots left show on each card, so students see availability without opening anything.</figcaption></figure>
<figure class="shot"><img src="assets/s-card.jpg" alt="Card expands in place" loading="lazy"><figcaption><b>Card expands in place.</b> Details (place, time, skill level, spots left) open inside the feed, and one purple button reads &quot;Join&quot;. It keeps students on one screen and lowers the effort of saying yes.</figcaption></figure>
<figure class="shot"><img src="assets/s-going.jpg" alt="Who's going" loading="lazy"><figcaption><b>Who's going.</b> Every person has a + Connect button, with a short hint above. This fixed the round 1 problem where only the host had a +. A progress bar shows how full the activity is, and chat is a small button.</figcaption></figure>
<figure class="shot"><img src="assets/s-sent.jpg" alt="Undo and pending" loading="lazy"><figcaption><b>Undo and pending.</b> A toast confirms the request and offers Undo, and the button changes to Pending. Students get feedback and an easy way out, and no confirmation dialog interrupts them.</figcaption></figure>
<figure class="shot"><img src="assets/s-notif.jpg" alt="Notifications" loading="lazy"><figcaption><b>Notifications.</b> Short, useful alerts such as accepted requests, with a Clear all button. Notifications are kept to what matters, since unwanted notifications were a reason to quit in our survey.</figcaption></figure>
<figure class="shot"><img src="assets/s-profile.jpg" alt="Connections on profile" loading="lazy"><figcaption><b>Connections on profile.</b> Connections and interests sit on a plain profile, so a new connection becomes a real person you can recognize at the next activity.</figcaption></figure>
</div>
<h3>Task 4: post an activity and track who joins</h3>
<div class="shots">
<figure class="shot"><img src="assets/s-errors.jpg" alt="Errors say what to fix" loading="lazy"><figcaption><b>Errors say what to fix.</b> Required fields are marked and each error sits next to its field in plain words, for example &quot;Pick a category&quot;.</figcaption></figure>
<figure class="shot"><img src="assets/s-filled.jpg" alt="One short form" loading="lazy"><figcaption><b>One short form.</b> Title, category, date and time, location, and available spots. &quot;Available spots&quot; with a minus/plus stepper and a helper line replaced the confusing &quot;People needed&quot; field.</figcaption></figure>
<figure class="shot"><img src="assets/s-posted.jpg" alt="Posted" loading="lazy"><figcaption><b>Posted.</b> A confirmation card shows how the activity will look on Explore, with 1/4 going, and a Manage button for what happens next.</figcaption></figure>
<figure class="shot"><img src="assets/s-manage.jpg" alt="Manage" loading="lazy"><figcaption><b>Manage.</b> The organizer sees who joined and when, can connect with them, open the group chat, edit or cancel. Everything needed after posting is on one screen.</figcaption></figure>
<figure class="shot"><img src="assets/s-discard.jpg" alt="Safe to back out" loading="lazy"><figcaption><b>Safe to back out.</b> Leaving an edit asks &quot;Discard your changes?&quot; and explains that the activity stays as it was and nobody is notified. Students can try things without fear of mistakes.</figcaption></figure>
<figure class="shot"><img src="assets/s-cancel.jpg" alt="Cancel tells who is told" loading="lazy"><figcaption><b>Cancel tells who is told.</b> The cancel screen lists exactly who will get a cancellation notice and warns that it cannot be undone, with &quot;Keep activity&quot; as an easy way out.</figcaption></figure>
</div>
<h3>How the design supports digital wellbeing</h3>
<p>The app has a clear purpose and an end: find or post an activity, join, then put the phone away. There is no endless feed, no swipe mechanic and no streaks. Three tabs (Explore, Create, Profile), one primary action per screen and plain language keep the time spent in the app short. Notifications are limited to useful events, and students are always told what will happen before it does (who is notified, what can be undone). That respects both their attention and their trust. Privacy and safety controls such as visibility settings and reporting were part of our earlier concept; they are next steps for a launch, not part of this tested prototype.</p>
''')

# ---------- REFLECTION ----------
page("reflection.html","Reflection",f'''
<h1 class="pg">Reflection</h1><p class="lead">What we learned, what did not work, and what we would do next.</p>
<h2>Team reflection</h2>
<div class="card ref">
<p>We started this project thinking the problem was loneliness. The survey told us something more useful: most students already describe their social life as established, and more than three quarters still wanted someone to join them for casual plans. That changed our idea of digital wellbeing. It is less about adding a place to socialize online and more about removing small frictions between wanting company and getting it, without the app competing for attention.</p>
<p>What worked was starting with three different ideas and merging the best of each. Combining Home/Explore, activity creation and circles gave us a design none of us would have drawn alone, and dropping swipe mode because another group found it confusing kept us honest about simplicity. Testing early paid off: a paper prototype exposed that only hosts had a connect button and that "people needed" confused people, problems we would not have caught from inside the team.</p>
<p>What did not work as well was research breadth. We surveyed 30 students, which gave us direction but not depth, and our round 2 testers were all seniors in technical or analytical majors who all rated both tasks 5 out of 5. High scores from similar people are encouraging but not strong evidence. Freshmen and international students, the people we say we are helping most, were under-represented. We also have a critical-mass risk we could only talk about, not test: an app for finding people is useless when few use it.</p>
<p>The design changed from three separate concepts to one consistent app, with + Connect on every person, "available spots" instead of "people needed", chat as a button and proper edit and cancel screens. Next we would test with first-year and international students, run a real pilot in one residence hall to see whether activity reaches critical mass, and check the Explore icon, which Azim said looks like Search.</p></div>
<h2>Individual reflections</h2>
<h3>Adilet Sharshekeev</h3>
<div class="card ref">
<p><b>Contribution.</b> I was mainly in charge of our usability testing research. I wrote the research plans, conducted most of the sessions, and uploaded the testing videos to YouTube. I also made sure Connect is accessible everywhere in the app, not just in the profile view or only for the host. On top of that, I captured screen recordings and drafted our Figma prototypes from the paper prototypes, and I kept communicating with the team about my progress and what was still left for everyone.</p>
<p><b>A moment that surprised me.</b> How differently people got the tasks done. In round 1, Jacob was really good with the paper prototype and found his way around much faster and more easily. You might expect Spencer and Xandre to take about the same time, but they took much longer, and I think a lot of that came from how each of them perceives technology. Even Spencer, whom I would not have expected to struggle, got stuck here and there and took about four to five times as long as Jacob.</p>
<p><b>A decision I would change.</b> Limiting UE Connect to students who live on campus. Students who live off campus can still hang out and do a lot on campus, so locking the app to people primarily on campus narrowed its usage and the opportunities for those who commute. I would make it open and friendly to them too.</p>
<p><b>What I learned about human-centered design.</b> It is complex but fun, especially the exploration phase, where you test how people carry out actions and tasks, analyze it and revise it from their perspective. Something that makes sense to me as 2 + 2 is not always that obvious to others, and assuming it is is the easiest way to be wrong from the start. Being open-minded is what lets you accept and admit mistakes, make changes and stay flexible and understanding.</p>
<p><b>Future application.</b> I will definitely take the testing and planning skills into future projects to run better research and user testing. I never knew paper prototyping could be so fun to create, and it made me think outside the box and engage my creativity.</p></div>
<h3>Hriddhan (Ray) Gupta</h3>
<div class="card ref">
<p><b>Overview.</b> Starting this project with a comprehensive research plan and analyzing existing applications was one of our greatest strengths. Throughout the project, I gained valuable hands-on experience in user-centered design, prototype development, and transforming initial ideas into an interactive mobile application prototype using various digital technologies.</p>
<p><b>Contribution.</b> User feedback played a significant role in our development process. I was responsible for designing the interest circles, user connection features, and safety and reporting functionalities. Receiving consistent feedback from our peers allowed us to identify usability issues, make meaningful improvements, and refine our prototype each week. We also created a YouTube video demonstrating the application's functionality and overall user experience.</p>
<p><b>What I learned about human-centered design.</b> My biggest takeaway from this project was learning how to effectively present a prototype, collaborate with teammates who brought different perspectives and technical skills, and incorporate constructive feedback into the design process. This experience strengthened my understanding of human-computer interaction and demonstrated the importance of research, teamwork, and continuous improvement in developing a user-centered application.</p></div>
<h3>Bakhrom Nasurullaev</h3>
<div class="card ref">
<p><b>Overview.</b> Working on UE Connect this semester was a good experience for me because I got to see how an idea can turn into an actual application. As a computer science student, I usually focus more on coding and making sure everything works. But this project showed me that even if an application works perfectly, it doesn't mean people will find it easy to use.</p>
<p><b>Contribution.</b> During the project, I mainly worked on the activity creation flow, helped with the prototype, conducted usability testing, and worked on our final promotional video. I also collected feedback from students to see what they liked and what we could improve.</p>
<p><b>A moment that surprised me.</b> One thing that surprised me was the usability testing. Before we started, I thought our application was pretty simple to navigate. Most of the students we tested agreed and said it was easy to use and helpful. However, one student mentioned that the Explore icon looked too similar to the Search icon. I honestly hadn't thought about that before. It was a small detail, but it made me realize that users might notice problems that we don't see because we're already familiar with the application.</p>
<p><b>What stood out in our interviews.</b> I also found our interviews interesting. Some students said they usually find out about campus events through Instagram, friends, or university emails. This made me think about how useful UE Connect could be, especially for students who want to participate in activities but don't always know what's happening around campus.</p>
<p><b>A decision I would change.</b> If I could do something differently, I would probably start testing our designs earlier. We spent a lot of time working on the prototype, and I think getting feedback sooner would have helped us make better decisions before putting too much time into certain features.</p>
<p><b>The promotional video.</b> Another part I enjoyed was making our promotional video. We wanted to show how the application could actually help students instead of just showing its features. We created a story about two students who were preparing for exams and used UE Connect to find each other for a study session. I think showing a real-life example made the purpose of our project easier to understand.</p>
<p><b>What I learned and how I will apply it.</b> Overall, I learned that building a good application is not only about the technical side. You also have to think about the people who will use it. In my future projects, I want to spend more time getting feedback from users instead of assuming that something is easy just because it makes sense to me.</p></div>
''')

# ---------- TEAM ----------
def member(ini,name,role,txt,img=None):
    av = f'<img src="assets/{img}" alt="Photo of {name}">' if img else ini
    return f'<div class="card"><div class="who"><div class="av">{av}</div><div><h3 style="margin:0">{name}</h3><span style="color:var(--mut)">{role}</span></div></div><p>{txt}</p></div>'
page("team.html","Team",f'''
<h1 class="pg">Team</h1><p class="lead">Three UE students, one shared design.</p>
<div class="grid g3">
{member("RG","Hriddhan (Ray) Gupta","Interest circles and safety","Designed the interest circles and the safety and privacy features that are in the final design, and took part in research, testing and the final prototype.","ray.jpg")}
{member("AS","Adilet Sharshekeev","Usability testing and Figma prototyping","Planned and ran most of the usability tests, uploaded the testing videos, made sure Connect is reachable from every screen, drafted the Figma prototypes from our paper prototypes, and kept the team in sync on progress. Also designed the Home and Explore structure and people search.","adilet.jpg")}
{member("BN","Bakhrom Nasurullaev","Activity creation","Designed the activity-creation flow (Task 4), helped build the prototype, ran usability tests and collected student feedback, and made the final promotional video.","Bakhrom.png")}</div>
<h2>AI use statement</h2>
<div class="card"><p>We used Claude, an AI assistant from Anthropic, to help prepare this portfolio website and some earlier course material. In this portfolio it helped us organize our milestone documents into a story, draft page text and build the site's HTML and styling. It also helped us tidy captions and check the structure against the assignment.</p>
<p>The research, survey, sketches, paper and Figma prototypes, usability tests and all findings are our own work and come from our real milestone submissions. We reviewed and edited the AI-assisted text and we are responsible for everything on this site.</p></div>
<h2>Course</h2><p>CS 350 Introduction to HCI, University of Evansville, Fall 2026. Project: UE Connect.</p>
''')
