import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:golden_tree_app/main.dart';
import 'package:golden_tree_app/state/app_state.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  testWidgets('Golden Tree 5 tabs navigate, filter treasures, and track stamps',
      (WidgetTester tester) async {
    tester.view.physicalSize = const Size(412, 915);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.resetPhysicalSize);
    addTearDown(tester.view.resetDevicePixelRatio);

    SharedPreferences.setMockInitialValues({});
    final appState = await AppState.load();

    await tester.pumpWidget(GoldenTreeApp(appState: appState));
    await tester.pumpAndSettle();

    // Home tab renders brand header and Stitch hero copy
    expect(find.text('THE GOLDEN TREE'), findsOneWidget);
    expect(find.text('TIMELESS TREASURES'), findsOneWidget);

    // Navigate to Treasures tab
    await tester.tap(find.text('Treasures'));
    await tester.pumpAndSettle();
    expect(find.text('Elgin 14k Gold Pocket Watch'), findsOneWidget);

    // Search for a non-existent item -> empty state
    await tester.enterText(find.byType(TextField), 'zzznonexistent');
    await tester.pumpAndSettle();
    expect(find.text('No matching treasures found'), findsOneWidget);

    // Filter search and tap a treasure to open detail sheet
    await tester.enterText(find.byType(TextField), 'Pocket Watch');
    await tester.pumpAndSettle();
    final watch = find.text('Elgin 14k Gold Pocket Watch');
    await tester.ensureVisible(watch);
    await tester.tap(watch);
    await tester.pumpAndSettle();
    expect(find.text('Call About This Piece'), findsOneWidget);

    // Close bottom sheet
    await tester.tapAt(const Offset(10, 10));
    await tester.pumpAndSettle();

    // Navigate to Gallery tab
    await tester.tap(find.text('Gallery'));
    await tester.pumpAndSettle();
    expect(find.text('CURATED GALLERY'), findsOneWidget);

    // Navigate to Gifts tab and tap 9th stamp to unlock 15% OFF
    await tester.tap(find.text('Gifts'));
    await tester.pumpAndSettle();
    expect(find.text('0 / 9 Stamps'), findsOneWidget);
    await tester.tap(find.byKey(const Key('stamp_8')));
    await tester.pumpAndSettle();
    expect(find.text('Benefit Unlocked ✓'), findsOneWidget);

    // Navigate to Visit tab
    await tester.tap(find.text('Visit'));
    await tester.pumpAndSettle();
    expect(find.text('Visit The Gallery'), findsOneWidget);
    expect(find.text('127 E. Maple St., Gladwin, MI 48624'), findsOneWidget);
  });
}
