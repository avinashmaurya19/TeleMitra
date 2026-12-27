import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

class AppRoutes {
  static const String splash = '/';
  static const String welcome = '/welcome';
  static const String parentAuth = '/auth/parent';
  static const String childOnboarding = '/onboarding/child';
  static const String home = '/home';
  static const String storyCreate = '/story/create';
  static const String storyNarrator = '/story/narrator';
  static const String storyGenerating = '/story/generating';
  static const String storyDetails = '/story/details';
  static const String storyPlayer = '/story/player';
  static const String library = '/library';
  static const String parentDashboard = '/parent/dashboard';
  static const String myNarrators = '/parent/narrators';
  static const String recordVoice = '/parent/record-voice';
  static const String bedtime = '/bedtime';
}

final GoRouter appRouter = GoRouter(
  initialLocation: AppRoutes.welcome,
  routes: [
    GoRoute(
      path: AppRoutes.welcome,
      builder: (context, state) => const Scaffold(
        body: Center(child: Text("Welcome to TaleMitra")),
      ),
    ),
    GoRoute(
      path: AppRoutes.home,
      builder: (context, state) => const Scaffold(
        body: Center(child: Text("Child Home")),
      ),
    ),
    GoRoute(
      path: AppRoutes.storyCreate,
      builder: (context, state) => const Scaffold(
        body: Center(child: Text("Create Story")),
      ),
    ),
    GoRoute(
      path: AppRoutes.storyPlayer,
      builder: (context, state) => const Scaffold(
        body: Center(child: Text("Story Player")),
      ),
    ),
    GoRoute(
      path: AppRoutes.parentDashboard,
      // Keep parent features inaccessible until the authentication guard exists.
      redirect: (context, state) => AppRoutes.welcome,
    ),
  ],
);
