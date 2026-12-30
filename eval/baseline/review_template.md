# Zero-shot BART baseline - manual review template

Fill in the five review fields per dialogue. Gold satisfaction labels
are hidden until the review is complete (see review_filled.md).

## dlg_000473

**Original dialogue:**

Customer: Hi, I was wondering if I could switch to a different plan? My current one isn't really working for me.
Agent: Hello! I'd be happy to help you with that. Can you please tell me which plan you're currently on?
Customer: I'm on the basic plan, but I think I need something with more data.
Agent: Got it! We have a few options with more data. I recommend the standard plan, which offers double the data for a small increase in price.
Customer: Okay, that sounds good. I’ll go with the standard plan. Thanks for your help!

**Generated summary:**

Customer: I was wondering if I could switch to a different plan. My current one isn't really working for me. Agent: We have a few options with more data. I recommend the standard plan, which offers double the data for a small increase in price.Customer: Okay, that sounds good. I’ll go with the standard plans.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000082

**Original dialogue:**

Customer: Hi, I just noticed a charge on my account for $150, but I didn't confirm any payment. Can you help me with this?
Agent: Hello! I’m sorry to hear about the unexpected charge. Let me check your account details to see what happened.
Customer: Thanks, I appreciate it. I really don’t remember authorizing that amount.
Agent: I understand your concern. It looks like there was a charge of $150 made yesterday. Can you confirm if you were trying to make a purchase?
Customer: No, I wasn’t. I was just browsing. This is really frustrating.
Agent: I apologize for the inconvenience. I will escalate this issue to our billing department for further investigation.
Customer: Okay, that sounds good. How long will it take to resolve?
Agent: Typically, it takes about 24 to 48 hours for them to respond. I’ll make sure they prioritize your case.
Customer: Alright, I hope it gets sorted out quickly.
Agent: Thank you for your patience! I’ll close this case for now, and you should hear back soon.
Customer: Wait, are you sure it’s closed? I still need to know what happened with that charge.

**Generated summary:**

Customer: Hi, I just noticed a charge on my account for $150, but I didn't confirm any payment. Can you help me with this?rupulousAgent: Hello! I’m sorry to hear about the unexpected charge. Customer: Thanks, I appreciate it. I really don’t remember authorizing that amount.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000016

**Original dialogue:**

Customer: Hi, I'm getting a 500 error when I try to access my account. Can you help?
Agent: Hello! I’m sorry to hear that you’re experiencing a 500 error. This usually indicates a server issue. Let me check your account status.
Customer: Thanks, I really need to get in there. It's been a while.
Agent: I understand how important this is. I see that our server is currently undergoing maintenance, which might be causing the error. It should be resolved shortly.
Customer: Okay, do you have an estimate on when it will be back up?
Agent: The maintenance is expected to be completed within the next hour. I recommend trying again then. Thank you for your patience!

**Generated summary:**

Customer: Hi, I'm getting a 500 error when I try to access my account. Agent: I see that our server is currently undergoing maintenance, which might be causing the error. It should be resolved shortly. Customer: Okay, do you have an estimate on when it will be back up?

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000199

**Original dialogue:**

Customer: Hi, I was wondering what the difference is between your plans? I can't seem to find clear info on your site.
Agent: Hello! I'd be happy to help you with that. We have three main plans: Basic, Standard, and Premium. The Basic plan offers limited features, while Standard includes more options, and Premium has all the features available.
Customer: Okay, but what specific features do each of them have? Like, what am I missing with Basic?
Agent: The Basic plan includes essential services like basic support and limited data. The Standard plan adds priority support and more data, while the Premium plan offers unlimited data and 24/7 support.
Customer: Got it, thanks for clarifying! I think I’ll go with Standard for now.

**Generated summary:**

Customer: Hi, I was wondering what the difference is between your plans. I can't seem to find clear info on your site. We have three main plans: Basic, Standard, and Premium. The Basic plan offers limited features, while Standard includes more options. Premium has all the features available.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000180

**Original dialogue:**

Customer: Hi, I have a question about the free trial terms. Can you help me with that?
Agent: Of course! I'd be happy to help you with the free trial terms. What specific information are you looking for?
Customer: I just want to know how long the trial lasts and if there are any charges after it ends.
Agent: The free trial lasts for 30 days, and you won't be charged during that period. However, after the trial ends, you will be automatically billed unless you cancel.
Customer: Okay, that makes sense. But what if I forget to cancel before the trial ends?
Agent: If you forget to cancel, you will be charged for the next billing cycle. I recommend setting a reminder to cancel if you decide not to continue.
Customer: Thanks for the info! I think I need to check with someone else about this.
Agent: I understand. If you have any more questions or need further assistance, I can escalate this to a specialist for you.

**Generated summary:**

Customer: I just want to know how long the trial lasts and if there are any charges after it ends. The free trial lasts for 30 days, and you won't be charged during that period. However, after the trial ends, you will be automatically billed unless you cancel.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000166

**Original dialogue:**

Customer: Hi, I have a question about my subscription tariff. I think I'm being charged incorrectly.
Agent: Hello! I’d be happy to help you with that. Can you please provide me with your account number or the email associated with your subscription?
Customer: Sure, it's user@example.com.
Agent: Thank you! Let me check your account details for you.
Customer: Okay, thanks.
Agent: I see that your subscription is currently on the standard plan. Can you tell me what specific charges seem incorrect?
Customer: I was told I would get a discount, but I don't see it on my bill.
Agent: I understand your concern. It looks like there was a promotion that should have applied. I will escalate this issue to our billing department for further review.
Customer: Alright, I appreciate that. I hope it gets sorted out soon.

**Generated summary:**

Customer: Hi, I have a question about my subscription tariff. I think I'm being charged incorrectly. Can you please provide me with your account number or the email associated with your subscription? customer: Sure, it's user@example.com. customer: Okay, thanks.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000103

**Original dialogue:**

Customer: Hi, I have a question about my tariff plan. Are there any limitations on the features?
Agent: Hello! I'd be happy to help you with that. Yes, there are some limitations depending on the specific tariff plan you have.
Customer: Can you tell me what those limitations are? Like, are there any data caps or restrictions?
Agent: Sure! Most plans have a data cap, and some features like international calls may not be included. It really depends on your specific plan.
Customer: Okay, I see. So, if I want more data or features, I would need to upgrade my plan?
Agent: Exactly! Upgrading your plan would give you access to more data and additional features. Would you like assistance with that?
Customer: No, that's fine for now. Thanks for the info!

**Generated summary:**

Customer: Hi, I have a question about my tariff plan. Are there any limitations on the features?Agent: Hello! I'd be happy to help you with that. Yes, there are some limitations depending on the specific tariff plan you have. Most plans have a data cap, and some features like international calls may not be included.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000074

**Original dialogue:**

Customer: Hi, I tried to use a promo code at checkout, but it didn't work. Can you help?
Agent: Of course! I’m sorry to hear that. Can you please provide me with the promo code you used?
Customer: Sure, it was SAVE20.
Agent: Thank you! I see that the promo code SAVE20 is valid, but it may have expired. Let me check that for you.
Customer: Oh, I see. Thanks for looking into it!

**Generated summary:**

Customer: Hi, I tried to use a promo code at checkout, but it didn't work. Can you please provide me with the promo code you used?Customer: Sure, it was SAVE20. I see that the promoCode is valid, but I think it may have expired.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000391

**Original dialogue:**

Customer: Hi, I just got a notification about a price increase on my tariff. Can you explain why this is happening?
Agent: Hello! Thank you for reaching out. The price increase is due to changes in our service costs, which we periodically review. However, I can’t provide specific details about the policy changes at this moment.
Customer: That’s frustrating. I’ve been a loyal customer for years, and I don’t understand why I’m being charged more.
Agent: I completely understand your concern. It's important to us to keep our customers happy. Unfortunately, I can't give you the exact reasons for the increase, but it’s a standard procedure we follow.
Customer: I see, but it feels like there should be more transparency. Is there anything I can do to avoid this increase?
Agent: I appreciate your feedback. While I can't offer a solution right now, I recommend checking our website for any promotions that might apply to you. We value your loyalty, and I hope you find something that works for you.

**Generated summary:**

Customer: Hi, I just got a notification about a price increase on my tariff. Can you explain why this is happening?Agent: Hello! Thank you for reaching out. The price increase is due to changes in our service costs. However, I can't provide specific details about the policy changes at this moment.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000063

**Original dialogue:**

Customer: Hi, I’m trying to understand the difference between your plans. Can you help me with that?
Agent: Of course! We have three main plans: Basic, Standard, and Premium. The Basic plan offers limited features, while Standard includes more options, and Premium has all the features available.
Customer: Okay, but what specific features do each of them have? I’m a bit confused.
Agent: Sure! The Basic plan includes basic support and limited data. The Standard plan adds priority support and more data, while the Premium plan offers unlimited data and 24/7 support.
Customer: That makes sense. But I’m not sure which one I should choose for my needs.
Agent: I understand. It really depends on how much data you use and the level of support you prefer. If you need more personalized advice, I can escalate this to our specialist team.
Customer: Yeah, I think that would be helpful. I want to make sure I choose the right plan.
Agent: Absolutely! I’ll escalate your request now, and someone from our specialist team will reach out to you shortly.

**Generated summary:**

Customer: Hi, I’m trying to understand the difference between your plans. Can you help me with that?Agent: Of course! We have three main plans: Basic, Standard, and Premium. The Basic plan offers limited features, while Standard includes more options. Premium has all the features available.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000433

**Original dialogue:**

Customer: Hi, I'm having a problem with my computer. It keeps freezing and crashing.
Agent: Hello! I'm sorry to hear that you're experiencing issues. Can you please tell me when this started happening?
Customer: It started a few days ago, but it's getting worse. I can't even open some programs.
Agent: Thank you for the information. Have you installed any new software or updates recently?
Customer: Yeah, I updated my operating system last week. Maybe that's the cause?
Agent: It's possible. Let's try rolling back the update to see if that resolves the issue. Would you like me to guide you through that?
Customer: Sure, that sounds good. What do I need to do?
Agent: First, go to the settings menu and look for 'Update & Security'. Then select 'View update history'.
Customer: Okay, I see that. What next?
Agent: Now, click on 'Uninstall updates' at the top. You should see the recent update there.
Customer: I found it! I’ll uninstall it now. Thanks for your help!

**Generated summary:**

Customer: Hi, I'm having a problem with my computer. It keeps freezing and crashing. Can you please tell me when this started happening?Customer: It started a few days ago, but it's getting worse. I can't even open some programs. Have you installed any new software or updates recently?

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000298

**Original dialogue:**

Customer: Hi, I tried to make a payment, but it failed. Can you help me with that?
Agent: Hello! I'm sorry to hear that your payment didn't go through. Can you please tell me what payment method you used?
Customer: I used my credit card. It just said the payment failed.
Agent: Thank you for that information. Sometimes, payments fail due to issues with the card. Have you checked if your card has sufficient funds?
Customer: Yes, I checked. There are enough funds.
Agent: I see. In that case, I recommend trying to process the payment again. Just go to the payment page and enter your card details.
Customer: I already did that, and it still failed.
Agent: I apologize for the inconvenience. Can you please try refreshing the page and then attempt the payment again?
Customer: I did that too, but it still doesn't work.
Agent: I understand. Sometimes, clearing your browser's cache can help. Please try that and then attempt the payment again.
Customer: Okay, I will try that. But I really hope it works this time.
Agent: I hope so too! If it still fails, please let me know, and we can look into it further.
Customer: Alright, thanks for your help.
Agent: You're welcome! If you have any other questions, feel free to reach out.

**Generated summary:**

Customer: Hi, I tried to make a payment, but it failed. Can you help me with that?rupulousAgent: Hello! I'm sorry to hear that your payment didn't go through. Sometimes, payments fail due to issues with the card. Have you checked if your card has sufficient funds? Customer: Yes, I checked.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000026

**Original dialogue:**

Customer: Hi, I noticed a charge on my account after I canceled my subscription. Can you help me with this?
Agent: Hello! I’m sorry to hear that you’ve been charged after cancellation. Let me look into your account to see what happened.
Customer: Thanks, I really appreciate it. I thought the cancellation was effective immediately.
Agent: I understand your concern. I’ll check the cancellation date and the billing cycle to clarify this for you.
Customer: Okay, that would be great. I just want to make sure I’m not charged again.
Agent: Absolutely, I’ll make sure to resolve this. It looks like your cancellation was processed, but the charge was from the previous billing cycle.
Customer: Oh, I see. So it’s just a timing issue?
Agent: Yes, exactly! The charge was generated before the cancellation took effect. I can confirm that you won’t be charged again.
Customer: That’s a relief! Thank you for clarifying.
Agent: You’re welcome! I’ll also send you a confirmation email regarding your cancellation and the billing details.
Customer: Perfect, I’ll keep an eye out for that.
Agent: If you have any more questions or need further assistance, feel free to reach out. Have a great day!

**Generated summary:**

Customer: I noticed a charge on my account after I canceled my subscription. I thought the cancellation was effective immediately. The charge was generated before the cancellation took effect. The cancellation was processed, but the charge was from the previous billing cycle. Customer: Oh, I see. So it’s just a timing issue?

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000022

**Original dialogue:**

Customer: Hi, I'm not receiving any notifications from your app. It's been a few days now.
Agent: Hello! I'm sorry to hear that you're having trouble with notifications. Let me help you with that. Can you please confirm if your notification settings are enabled in the app?
Customer: Yeah, I checked and they are on. I even reinstalled the app, but still nothing.
Agent: Thank you for checking that. Sometimes, notifications can be affected by device settings as well. Could you check if notifications are allowed for our app in your device settings?
Customer: Okay, let me see... Yes, it says notifications are allowed.
Agent: Great! One more thing to try is to clear the app cache. This can sometimes resolve issues with notifications. Would you like instructions on how to do that?
Customer: Sure, that would be helpful.
Agent: To clear the cache, go to your device settings, find the app in the list, and select 'Clear Cache.' After that, restart the app and see if the notifications come through.
Customer: Alright, I did that and now I'm getting notifications! Thanks for your help!

**Generated summary:**

Customer: Hi, I'm not receiving any notifications from your app. It's been a few days now. Can you please confirm if your notification settings are enabled in the app?Customer: Yeah, I checked and they are on. I even reinstalled the app, but still nothing.Agent: One more thing to try is to clear the app cache. This can sometimes resolve issues with notifications.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000066

**Original dialogue:**

Customer: Hi, I'm having an issue with my payment. It's taking way too long to process.
Agent: Hello! I’m sorry to hear that you’re experiencing a delay with your payment. Can you please provide me with your order number?
Customer: Sure, it's ORDER_12345.
Agent: Thank you for that. Let me check the status of your payment for you.
Customer: Okay, I appreciate it.
Agent: It looks like your payment is currently being processed. It can sometimes take a bit longer due to high traffic.
Customer: I see. Is there anything I can do to speed it up?
Agent: Unfortunately, there's nothing you can do on your end. However, I can assure you that it should be completed shortly.
Customer: Alright, thanks for the update. I’ll keep an eye on it.

**Generated summary:**

Customer: Hi, I'm having an issue with my payment. It's taking way too long to process. Customer: Can you please provide me with your order number? Customer: Sure, it's ORDER_12345.Customer: Alright, thanks for the update. I'll keep an eye on it.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000161

**Original dialogue:**

Customer: Hi, I noticed my bill went up this month. Can you explain why?
Agent: Hello! I’d be happy to help you with that. The price increase is due to adjustments in our tariff rates, which were implemented to maintain service quality.
Customer: Oh, I see. But I thought my plan was locked in for a year?
Agent: I understand your concern. While many plans do have fixed rates, some tariffs can change based on market conditions. Let me check your specific plan details.
Customer: Thanks, I appreciate it.
Agent: It looks like your plan does have a clause that allows for adjustments. However, I can offer you some alternative plans that might better suit your needs.
Customer: That would be great! What do you have?
Agent: We have a few options with lower rates and similar features. I can send you the details via email if that works for you.
Customer: Sure, that sounds good. Thanks for your help!

**Generated summary:**

Customer: Hi, I noticed my bill went up this month. Can you explain why? The price increase is due to adjustments in our tariff rates, which were implemented to maintain service quality. However, I can offer you some alternative plans that might better suit your needs.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000173

**Original dialogue:**

Customer: Hi, I was supposed to get a refund for my order, but it's been over two weeks and I haven't seen anything yet.
Agent: Hello! I apologize for the delay in your refund. Can you please provide me with your order number so I can check the status for you?
Customer: Sure, it's ORDER_12345.
Agent: Thank you! Let me look that up for you. It appears that your refund was processed, but it may take a few days to reflect in your account.
Customer: Okay, but I thought it would be quicker. Is there anything else I can do to speed it up?
Agent: I understand your concern. Unfortunately, once the refund is processed, it depends on your bank. However, I recommend checking with them if it doesn't appear in a few more days.

**Generated summary:**

Customer: I was supposed to get a refund for my order, but it's been over two weeks and I haven't seen anything yet.Agent: Hello! I apologize for the delay in your refund. Can you please provide me with your order number so I can check the status for you?Customer: Sure, it's ORDER_12345.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000361

**Original dialogue:**

Customer: Hi, I need help with a partial refund for my order. I was charged for an item I didn't receive.
Agent: Hello! I'm sorry to hear that. Can you please provide me with your order number so I can look into this for you?
Customer: Sure, it's ORDER_12345.
Agent: Thank you! I see that the order was processed correctly on our end. You might want to check with the delivery service about the missing item.
Customer: Okay, but I still think I should get a refund for that item.

**Generated summary:**

Customer: Hi, I need help with a partial refund for my order. I was charged for an item I didn't receive. Can you please provide me with your order number so I can look into this for you?Customer: Sure, it's ORDER_12345.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000442

**Original dialogue:**

Customer: Hi, I’m trying to understand the difference between your plans. Can you help me with that?
Agent: Of course! We have three main plans: Basic, Standard, and Premium. The Basic plan offers limited features, while the Standard plan includes more options, and the Premium plan has all the features available.
Customer: Got it. What are the specific features that come with the Standard plan?
Agent: The Standard plan includes unlimited calls, 10GB of data, and access to our customer support. It’s a great option if you need more than the Basic plan offers.

**Generated summary:**

The Standard plan includes unlimited calls, 10GB of data, and access to our customer support. It’s a great option if you need more than the Basic plan offers. The Premium plan has all the features available. The Standard plan offers more options, while the Premium plan includes more options.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:

## dlg_000017

**Original dialogue:**

Customer: Hi, I noticed a charge on my account that I didn't confirm. Can you help me with this?
Agent: Hello! I’d be happy to help you with that. Can you please provide me with the charge amount and the date it occurred?
Customer: Sure, it was for $49.99 on March 5th.
Agent: Thank you for the information. Let me check your account for that transaction.
Customer: Okay, thanks.
Agent: I see the charge you mentioned. It appears to be from a subscription that was set to auto-renew.
Customer: I didn't realize I had that set up. Can I get a refund?
Agent: Yes, I can process a refund for you. It should reflect in your account within 3-5 business days.
Customer: Great, I appreciate your help with this!

**Generated summary:**

Customer: I noticed a charge on my account that I didn't confirm. It appears to be from a subscription that was set to auto-renew. Can I get a refund? Customer: Yes, I can process a refund for you. It should reflect in your account within 3-5 business days.

### Review

- Issue:
- Outcome:
- Satisfaction signal:
- Unsupported information:
- Omissions:
