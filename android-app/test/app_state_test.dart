import 'package:flutter_test/flutter_test.dart';
import 'package:golden_tree_app/state/app_state.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  test('toggleSaved persists across AppState.load()', () async {
    SharedPreferences.setMockInitialValues({});
    final state = await AppState.load();

    expect(state.savedCount, 0);
    await state.toggleSaved(1);
    await state.toggleSaved(4);
    expect(state.isSaved(1), isTrue);
    expect(state.isSaved(4), isTrue);
    expect(state.savedCount, 2);

    final reloaded = await AppState.load();
    expect(reloaded.savedIds, {1, 4});

    await reloaded.toggleSaved(1);
    expect(reloaded.isSaved(1), isFalse);
    expect(reloaded.savedCount, 1);
  });

  test('toggleStamp updates count up to 9, unlocks, and resets', () async {
    SharedPreferences.setMockInitialValues({});
    final state = await AppState.load();

    expect(state.stampCount, 0);
    expect(state.isUnlocked, isFalse);

    await state.toggleStamp(8);
    expect(state.stampCount, 9);
    expect(state.isUnlocked, isTrue);

    await state.toggleStamp(4);
    expect(state.stampCount, 4);
    expect(state.isUnlocked, isFalse);

    await state.resetStamps();
    expect(state.stampCount, 0);
  });

  test('out-of-range stored gt_stamps clamps safely to 0..9', () async {
    SharedPreferences.setMockInitialValues({AppState.stampsKey: 42});
    final high = await AppState.load();
    expect(high.stampCount, 9);
    expect(high.isUnlocked, isTrue);

    SharedPreferences.setMockInitialValues({AppState.stampsKey: -5});
    final low = await AppState.load();
    expect(low.stampCount, 0);
    expect(low.isUnlocked, isFalse);
  });
}
