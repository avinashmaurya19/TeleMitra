import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:talemitra/core/router/app_router.dart';
import 'package:talemitra/main.dart';

void main() {
  testWidgets('welcome starts without network fonts; parent route stays locked',
      (tester) async {
    appRouter.go(AppRoutes.welcome);
    await tester.pumpWidget(TaleMitraApp(theme: ThemeData.light()));
    await tester.pumpAndSettle();
    expect(find.text('Welcome to TaleMitra'), findsOneWidget);

    appRouter.go(AppRoutes.parentDashboard);
    await tester.pumpAndSettle();
    expect(find.text('Welcome to TaleMitra'), findsOneWidget);
    expect(find.text('Parent Dashboard (Protected)'), findsNothing);
  });
}
