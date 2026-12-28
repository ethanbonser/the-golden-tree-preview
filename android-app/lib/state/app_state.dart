import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// Persistent app state for saved treasures and Collector's Club stamps.
class AppState extends ChangeNotifier {
  AppState({
    required SharedPreferences prefs,
    Set<int>? initialSavedIds,
    int initialStampCount = 0,
  })  : _prefs = prefs,
        _savedIds = initialSavedIds ?? <int>{},
        _stampCount = initialStampCount.clamp(0, maxStamps);

  static const String savedKey = 'gt_saved';
  static const String stampsKey = 'gt_stamps';
  static const int maxStamps = 9;

  final SharedPreferences _prefs;
  final Set<int> _savedIds;
  int _stampCount;

  Set<int> get savedIds => Set<int>.unmodifiable(_savedIds);
  int get savedCount => _savedIds.length;
  int get stampCount => _stampCount;
  bool get isUnlocked => _stampCount >= maxStamps;

  bool isSaved(int id) => _savedIds.contains(id);

  /// Load persisted favorites and loyalty stamp count from SharedPreferences.
  static Future<AppState> load() async {
    final prefs = await SharedPreferences.getInstance();
    final rawSaved = prefs.getStringList(savedKey) ?? const <String>[];
    final parsedSaved = rawSaved.map(int.tryParse).whereType<int>().toSet();
    final rawStamps = prefs.getInt(stampsKey) ?? 0;
    return AppState(
      prefs: prefs,
      initialSavedIds: parsedSaved,
      initialStampCount: rawStamps.clamp(0, maxStamps),
    );
  }

  Future<void> toggleSaved(int id) async {
    if (!_savedIds.add(id)) {
      _savedIds.remove(id);
    }
    notifyListeners();
    await _prefs.setStringList(
      savedKey,
      _savedIds.map((e) => e.toString()).toList(),
    );
  }

  /// Tapping stamp `index` (0-based): if already stamped, sets count to `index`;
  /// otherwise sets count to `index + 1`.
  Future<void> toggleStamp(int index) async {
    if (index < 0 || index >= maxStamps) return;
    _stampCount = index < _stampCount ? index : index + 1;
    notifyListeners();
    await _prefs.setInt(stampsKey, _stampCount);
  }

  Future<void> resetStamps() async {
    _stampCount = 0;
    notifyListeners();
    await _prefs.setInt(stampsKey, 0);
  }
}
