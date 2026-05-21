# Contributing guide

The F-Droid community welcomes your contribution. Without the community, there
would be no Repomaker. To make it easy for us to review and merge your pull
requests, we suggest that you follow these guidelines to make the process as
easy as possible.

## Table of content

- [Guide](#guide)
  - [Contribution checklist](#contribution-checklist)
  - [Creating a fork](#forking-the-repo)
  - [Making your contribution](#making-your-contribution)
  - [Creating an issue](#to-create-an-issue)
  - [Creating a merge request](#creating-a-merge-request)
  - [Contact us](#contact-us)
  - [Weekly office hours](#weekly-office-hours)

## Guide

### Contribution checklist

- [ ] Fork the main repository.
- [ ] Create a clone in my machine.
- [ ] Create an issue in the issues tab
- [ ] Create a branch to make my changes and named it well.
- [ ] Commit my changes and give it an awesome commit message.
- [ ] Create a merge request and tag my issue in my merge request's description.


### Forking the repository

On the [Repomaker page](https://gitlab.com/fdroid/repomaker), click the fork
button to create a fork of the project in your account.  
Once you have forked the project, clone the repository to your development machine.

To clone the repository with `ssh` , run the command below in your terminal

```bash
$ git clone git@gitlab.com:@your_namespace/repomaker.git 
```

To clone the repository with `https` , run the command below in your terminal

```bash
$ git clone https://gitlab.com/@your_namespace/repomaker.git
```

After cloning the project successfully, you should see the project directory
listed in your current directory

```bash
$ ls
repomaker # This is the repomaker directory
```

change your working directory into repomaker.


### Making your contribution

Before creating a pull request, please head over to the [issues tab](https://gitlab.com/fdroid/repomaker/-/work_items)
and create a new issue. Give the issue a good description that clearly explains
your feature or fix.  

If your are contributing or creating a merge request for an existing issue,
please skip the above step but remember to mention the issue it addresses/closes
in the merge request's description.  

Keep pull requests small and focused. Large PRs will not be reviewed. Split big
contributions into smaller commits that add requirements gradually. This is
essential to ensure quick review times of your contiributions.  


#### To create an issue

In the top bar, select Search or go to and find your project.  

1. Either:

- In the left sidebar, select Plan > Work items, and then, in the upper-right
corner, select New item.  
- In the upper-right corner, select the plus sign ( + ) and then, under In this
project, select New work item.  
From the Type dropdown list, select Issue if it is not already selected.  

2.Complete the fields.  
  
3.Select Create issue.  

The newly created issue opens.  

Once you have created an issue, you can create a branch in your develompent
machine's repository and make your contribution.


#### Creating a merge request

To make a contribution, you should create a new branch and give it the name of
your feature.  

```bash
$ git checkout -b my-awesome-contribution 

```

After making your contributions in your branch, commit your changes, here is a
[good resource on how to write good commit messages](https://chris.beams.io/git-commit)
and create a merge request.  

Please mention the issue which your merge request closes in the merge request's
description. Gitlab makes this possible by automatically tagging the issue
number using the syntax #issue_number.


You're done now.

You can verify if you have taken all the steps by marking this
[checklist](#contribution-checklist) :).


### Contact us

To reach out or communicate with us, feel free to use any of the following channels 

- [Matrix channel](https://app.element.io/#/room/#fdroid-dev:f-droid.org)
- [OFTC IRC](https://webchat.oftc.net/?randomnick=1&channels=fdroid-dev&prompt=1)

### Weekly office hours

We also have scheduled meeting time to discuss important topics for F-Droid.
Anyone can come ask the core contributors questions.
The meeting is every Thursday, and changes every other week so that we can cover
more time zones.

The meeting times are listed below:

- *Odd* weeks we meet at *11:30 UTC*
- *Even* weeks we meet at *18:00 UTC*

We use Jitsi voice/video, you can find a link to the meeting room [here](https://meet.greenhost.net/fdroid).

To find out how your time compares from UTC from [click here](https://time.is/UTC#time_difference).  
You can also check the week number from [here](https://week-number.org/),
alternatively, you can run the following command on any terminal to see the week
number.

```bash
$ date +%V
```

[Weekly agenda](https://pads.c3w.at/drive/#/2/drive/edit/-OZvi14qLQNyjcVle20631nj/).
