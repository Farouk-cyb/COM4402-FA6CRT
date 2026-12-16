**Began**

&#x20;       ***// initialising the variables***



**Questions** = {

&#x20; "What task you can do with power point?"

&#x20; "What Microsoft excel used for?"

&#x20; "what is minimum length for strong password?"

&#x20; "what malicious program?"

&#x20; "what software is used to prevent virus?"

&#x20; "why do we need to update our computers?"

&#x20; "What is computer peripheral?"

&#x20; "what does an operating system do?"

}



**Choices** = {

&#x20; { "1. Write a program code",

&#x20;   **"2. Create slide presentation",**

&#x20;   "3. Update your computer",

&#x20;   "4. Download Antivirus",}

&#x20;

&#x20; { **"1.Create spreadsheet",**

&#x20;   "2.Write long text paragraphs

&#x20;   "3.create a slideshow,

&#x20;   "4.Make a Zoom meeting,}

&#x20;

&#x20; { "1. 60 characters",

&#x20;   "2. 100 characters",

&#x20;   **"3. 12 characters",**

&#x20;   "4. No minimum",}

&#x20;

&#x20; { "1. Virus",

&#x20;   "2.Warm",

&#x20;   "3.Spyware",

&#x20;   **"4.All above"}**



&#x20; { "1.google chrome",

&#x20;   "2.Visual studio code",

&#x20;   "3.App store",

&#x20;   **"4.Antivirus Program"**,}



&#x20; { "1.to install latest version",

&#x20;   "2.to Add new security update,"

&#x20;   "3.prevent virus infection",

&#x20;   **"4.All Above"**}



&#x20;{ "1.Windows",

&#x20;  "2.Linux",

&#x20;  **"3.A component that connect to the motherboard"**

&#x20;  "4.A server"}



&#x20;{ "1.Allow user to interact with the computer",

&#x20;  "2.Manage computer hardware",

&#x20;  "3.Install Applications",

&#x20;  **"4.All Above"**}

}





Answers = { 2 , 1 , 3 , 4, 4, 4, 3, 4}



**scores = 0**

**Total Questions = Length(Questions)**

**Count = 0**



PRINT "\*\*Welcome to PoC Holton College\*\*"

PRINT "\*\*Please select the correct answer 1, 2, 3 or 4\*\*"



**Main loop**

While count < total

&#x20; PRINT "Questions" , count + 1

&#x20; PRINT "Question\[count]



&#x20; PRINT Choice\[count]\[0]

&#x20; PRINT Choice\[count]\[1]

&#x20; PRINT Choice\[count]\[2]

&#x20; PRINT Choice\[count]\[3]

&#x20; PRINT Choice\[count]\[4]

**INPUT**

&#x20; "Enter your choice"

&#x20; Answer convert TO UPERCASE

&#x20;

**IF** Answer = Answer{count} **THEN**

&#x20; score = score + 1

&#x20; Print "correct"

**ELSE**

&#x20; PRINT "wrong"

**ENDIT**

&#x20; count = count + 1

**ENDWHILE**

&#x20; Result = {Score / Total} \* 100

PRINT "YOU HAVE FINISHED YOUR QUIZE"

PRINT "YOU HAVE SCORED", score, " from" , total, "YOU HAVE ACHIVED", Result% ,.



**END**

&#x20;



&#x20;

&#x20;



&#x20;

&#x20;

&#x20;



&#x20;



&#x20;



&#x20;

&#x20;

