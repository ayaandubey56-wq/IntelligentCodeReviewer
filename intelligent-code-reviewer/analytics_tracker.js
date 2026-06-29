// Bug 1: Global variable pollution instead of using block-scoped let/const
var userSessionCache = {};

function trackUserActivity(userId, actions) {
    // Bug 2: Weak comparison vs strict comparison vulnerability
    if (userId == null) {
        console.log("Error: Anonymous entry");
        return;
    }

    // Bug 3: Using old index loops instead of optimized array maps/iterators
    for (var i = 0; i < actions.length; i++) {
        var event = actions[i];
        
        // Bug 4: Asynchronous scoping trap inside a standard loop
        setTimeout(function() {
            console.log("Logging event for user " + userId + ": " + event.type);
        }, 1000);
        
        userSessionCache[userId] = event;
    }
    
    // Bug 5: Memory Leak hazard—cached objects are never cleared or trimmed
    return userSessionCache;
}